(() => {
  "use strict";

  const SUGGESTED_TERMS = [
    "KeyError",
    "assertRaises",
    "list comprehension",
    "for loop",
    "pytest",
    "calculator",
  ];

  const DEBOUNCE_MS = 500;
  const SETTLE_FALLBACK_MS = 1500;

  const DIALOG_ID = "pagefind-search-dialog";
  const EMPTY_STATE_SELECTOR = "[data-pagefind-empty-state]";
  const INPUT_SELECTOR = ".pagefind-ui__search-input";
  const CLEAR_SELECTOR = ".pagefind-ui__search-clear";
  const MESSAGE_SELECTOR = ".pagefind-ui__message";
  const RESULT_SELECTOR = ".pagefind-ui__result";

  const instances = new Map();
  let modalState = null;
  let pendingModalInitialQuery = "";

  function getEmptyStateElement() {
    const dialog = document.getElementById(DIALOG_ID);
    return (
      dialog?.querySelector(EMPTY_STATE_SELECTOR) ||
      document.querySelector(EMPTY_STATE_SELECTOR)
    );
  }

  function getMessageText(container) {
    const msg = container?.querySelector(MESSAGE_SELECTOR);
    return msg ? msg.textContent.trim() : "";
  }

  function parseResultsCount(container) {
    const text = getMessageText(container);
    if (!text) {
      return { settled: false, count: null, messageText: "" };
    }
    if (/^(searching|loading)\b/i.test(text)) {
      return { settled: false, count: null, messageText: text };
    }
    if (/^no\s+results?\b/i.test(text)) {
      return { settled: true, count: 0, messageText: text };
    }
    const countMatch = text.match(/(\d[\d,]*)\s+results?\b/i);
    if (countMatch) {
      const parsed = Number.parseInt(countMatch[1].replace(/,/g, ""), 10);
      if (!Number.isNaN(parsed)) {
        return { settled: true, count: parsed, messageText: text };
      }
    }
    const resultItems = container.querySelectorAll(RESULT_SELECTOR);
    if (resultItems.length > 0) {
      return { settled: true, count: resultItems.length, messageText: text };
    }
    return { settled: false, count: null, messageText: text };
  }

  function messageMatchesQuery(messageText, query) {
    if (!messageText || !query) {
      return false;
    }
    return messageText.toLowerCase().includes(query.toLowerCase());
  }

  function emitGtagSearch(query, resultsCount, source) {
    if (!query || typeof window.gtag !== "function") {
      return;
    }
    window.gtag("event", "search", {
      search_term: query,
      results_count: resultsCount,
      search_source: source,
    });
    if (resultsCount === 0) {
      window.gtag("event", "search_no_results", {
        search_term: query,
        search_source: source,
      });
    }
  }

  function syncEmptyState(state) {
    const emptyState = state?.emptyState || getEmptyStateElement();
    if (!emptyState) {
      return;
    }
    const input = state?.container?.querySelector(INPUT_SELECTOR);
    const hasQuery = Boolean(input && input.value.trim().length > 0);
    emptyState.hidden = hasQuery;
  }

  function cancelPendingTimers(state) {
    if (!state) {
      return;
    }
    if (state.debounceTimer !== null) {
      window.clearTimeout(state.debounceTimer);
      state.debounceTimer = null;
    }
    if (state.fallbackTimer !== null) {
      window.clearTimeout(state.fallbackTimer);
      state.fallbackTimer = null;
    }
    state.pendingTrack = null;
  }

  function tryFlushPending(state, allowFallback) {
    if (!state || !state.pendingTrack) {
      return false;
    }
    const { query, source, previousMessage } = state.pendingTrack;
    const input = state.container?.querySelector(INPUT_SELECTOR);
    if (input && input.value.trim() !== query) {
      state.pendingTrack = null;
      return false;
    }

    const parsed = parseResultsCount(state.container);
    const hasFreshMessage =
      parsed.settled &&
      (parsed.messageText !== previousMessage ||
        messageMatchesQuery(parsed.messageText, query));

    if (!hasFreshMessage && !allowFallback) {
      return false;
    }

    const finalCount = parsed.settled
      ? parsed.count
      : state.container.querySelectorAll(RESULT_SELECTOR).length;

    if (state.fallbackTimer !== null) {
      window.clearTimeout(state.fallbackTimer);
      state.fallbackTimer = null;
    }
    state.pendingTrack = null;

    const dedupeKey = `${source}::${query}`;
    if (state.lastTrackedKey === dedupeKey) {
      return true;
    }
    state.lastTrackedKey = dedupeKey;
    emitGtagSearch(query, finalCount, source);
    return true;
  }

  function scheduleTrack(state, rawQuery, source, delayMs) {
    if (!state) {
      return;
    }
    cancelPendingTimers(state);
    const query = (rawQuery || "").trim();
    if (!query) {
      state.lastTrackedKey = "";
      return;
    }

    const previousMessage = getMessageText(state.container);
    const startSettleWatch = () => {
      state.pendingTrack = { query, source, previousMessage };
      if (!tryFlushPending(state, false)) {
        state.fallbackTimer = window.setTimeout(() => {
          tryFlushPending(state, true);
        }, SETTLE_FALLBACK_MS);
      }
    };

    if (delayMs <= 0) {
      startSettleWatch();
      return;
    }

    state.debounceTimer = window.setTimeout(() => {
      state.debounceTimer = null;
      startSettleWatch();
    }, delayMs);
  }

  function activateChip(term) {
    const state = modalState;
    const container = state?.container || document.getElementById("pagefind-modal-search");
    const ui = state?.ui || window.PumpingPythonSearch?.getModalUI?.();
    const input = container?.querySelector(INPUT_SELECTOR);

    if (state) {
      state.isProgrammaticInput = true;
    }
    try {
      if (input) {
        input.value = term;
        input.dispatchEvent(new Event("input", { bubbles: true }));
      }
    } finally {
      if (state) {
        state.isProgrammaticInput = false;
      }
    }

    if (ui && typeof ui.triggerSearch === "function") {
      ui.triggerSearch(term);
    }

    if (state) {
      syncEmptyState(state);
      scheduleTrack(state, term, "chip", 0);
    } else {
      const emptyState = getEmptyStateElement();
      if (emptyState) {
        emptyState.hidden = true;
      }
    }

    if (input && typeof input.focus === "function") {
      input.focus();
      const len = input.value.length;
      if (typeof input.setSelectionRange === "function") {
        input.setSelectionRange(len, len);
      }
    }
  }

  function renderEmptyStateChips(emptyState) {
    if (!emptyState || emptyState.dataset.chipsRendered === "true") {
      return;
    }

    const label = document.createElement("p");
    label.className = "pagefind-empty-label";
    label.id = "pagefind-suggested-label";
    label.textContent = "Popular topics";

    const list = document.createElement("div");
    list.className = "pagefind-chip-list";
    list.setAttribute("role", "group");
    list.setAttribute("aria-labelledby", label.id);

    for (const term of SUGGESTED_TERMS) {
      const button = document.createElement("button");
      button.type = "button";
      button.className = "pagefind-suggestion-chip";
      button.dataset.pagefindChip = term;
      button.textContent = term;
      button.addEventListener("click", () => {
        activateChip(term);
      });
      list.appendChild(button);
    }

    emptyState.replaceChildren(label, list);
    emptyState.dataset.chipsRendered = "true";
  }

  function attachContainerListeners(state) {
    const { container } = state;

    container.addEventListener("input", (event) => {
      const target = event.target;
      if (!target || !target.matches(INPUT_SELECTOR)) {
        return;
      }
      if (state.mode === "modal") {
        syncEmptyState(state);
      }
      if (state.isProgrammaticInput) {
        return;
      }
      scheduleTrack(state, target.value, "input", DEBOUNCE_MS);
    });

    container.addEventListener("click", (event) => {
      const clearBtn = event.target?.closest?.(CLEAR_SELECTOR);
      if (!clearBtn) {
        return;
      }
      cancelPendingTimers(state);
      state.lastTrackedKey = "";
      window.requestAnimationFrame(() => {
        if (state.mode === "modal") {
          syncEmptyState(state);
        }
      });
    });

    const observer = new MutationObserver(() => {
      if (state.mode === "modal") {
        syncEmptyState(state);
      }
      if (state.pendingTrack) {
        tryFlushPending(state, false);
      }
    });
    observer.observe(container, {
      childList: true,
      subtree: true,
      characterData: true,
    });
    state.observer = observer;
  }

  document.addEventListener("pagefind:ui-ready", (event) => {
    const detail = event.detail || {};
    const { mode, ui, container } = detail;
    if (!container) {
      return;
    }

    let state = instances.get(container);
    if (!state) {
      state = {
        mode,
        ui,
        container,
        emptyState: mode === "modal" ? getEmptyStateElement() : null,
        debounceTimer: null,
        fallbackTimer: null,
        pendingTrack: null,
        lastTrackedKey: "",
        isProgrammaticInput: false,
        observer: null,
      };
      instances.set(container, state);
      attachContainerListeners(state);
    } else {
      state.ui = ui;
    }

    if (mode === "modal") {
      modalState = state;
      if (state.emptyState) {
        renderEmptyStateChips(state.emptyState);
      }
      syncEmptyState(state);
      if (pendingModalInitialQuery) {
        const initialQuery = pendingModalInitialQuery;
        pendingModalInitialQuery = "";
        if (state.emptyState) {
          state.emptyState.hidden = true;
        }
        scheduleTrack(state, initialQuery, "input", DEBOUNCE_MS);
      }
    } else if (mode === "inline") {
      const initialQuery =
        new URLSearchParams(window.location.search).get("q")?.trim() || "";
      if (initialQuery) {
        scheduleTrack(state, initialQuery, "url", DEBOUNCE_MS);
      }
    }
  });

  document.addEventListener("pagefind:modal-open", (event) => {
    const query = (event.detail?.query || "").trim();
    const emptyState = getEmptyStateElement();
    if (emptyState) {
      renderEmptyStateChips(emptyState);
    }

    if (modalState) {
      if (query) {
        if (emptyState) {
          emptyState.hidden = true;
        }
        scheduleTrack(modalState, query, "input", DEBOUNCE_MS);
      } else {
        syncEmptyState(modalState);
      }
      return;
    }

    pendingModalInitialQuery = query;
    if (emptyState) {
      emptyState.hidden = Boolean(query);
    }
  });

  document.addEventListener("pagefind:modal-close", () => {
    pendingModalInitialQuery = "";
    if (modalState) {
      cancelPendingTimers(modalState);
    }
  });
})();
