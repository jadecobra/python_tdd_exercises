(() => {
  "use strict";

  const DIALOG_ID = "pagefind-search-dialog";
  const SEARCHBOX_ID = "searchbox";
  const HEADER_INPUT_ID = "search-input";
  const MODAL_MOUNT_ID = "pagefind-modal-search";
  const INLINE_SELECTOR = '[data-pagefind-search="inline"]';

  let assetPromise = null;
  let loadedBundlePath = null;
  let modalUI = null;
  let inlineUI = null;
  let previousActiveElement = null;

  function normalizeBundlePath(raw) {
    const value = raw || "/pagefind/";
    const withSlash = value.endsWith("/") ? value : `${value}/`;
    if (typeof window !== "undefined" && window.location?.href) {
      return new URL(withSlash, window.location.href).href;
    }
    return withSlash;
  }

  function resolveBundlePath(element) {
    const source =
      (element && element.getAttribute("data-pagefind-bundle-path")) ||
      document
        .querySelector("[data-pagefind-bundle-path]")
        ?.getAttribute("data-pagefind-bundle-path") ||
      "/pagefind/";
    return normalizeBundlePath(source);
  }

  function ensureStylesheet(href) {
    if (document.querySelector('link[data-pagefind-asset="css"]')) {
      return;
    }
    const link = document.createElement("link");
    link.rel = "stylesheet";
    link.href = href;
    link.setAttribute("data-pagefind-asset", "css");
    const overrideLink = document.querySelector('link[href*="pagefind-search.css"]');
    if (overrideLink && overrideLink.parentNode) {
      overrideLink.parentNode.insertBefore(link, overrideLink);
    } else {
      document.head.appendChild(link);
    }
  }

  function loadPagefindAssets(bundlePath) {
    if (typeof window.PagefindUI === "function") {
      return Promise.resolve(window.PagefindUI);
    }
    if (assetPromise && loadedBundlePath === bundlePath) {
      return assetPromise;
    }

    loadedBundlePath = bundlePath;
    ensureStylesheet(`${bundlePath}pagefind-ui.css`);

    assetPromise = new Promise((resolve, reject) => {
      const existing = document.querySelector('script[data-pagefind-asset="js"]');
      if (existing) {
        if (typeof window.PagefindUI === "function") {
          resolve(window.PagefindUI);
          return;
        }
        existing.addEventListener("load", () => resolve(window.PagefindUI), {
          once: true,
        });
        existing.addEventListener("error", reject, { once: true });
        return;
      }

      const script = document.createElement("script");
      script.src = `${bundlePath}pagefind-ui.js`;
      script.async = true;
      script.setAttribute("data-pagefind-asset", "js");
      script.addEventListener(
        "load",
        () => {
          if (typeof window.PagefindUI === "function") {
            resolve(window.PagefindUI);
          } else {
            assetPromise = null;
            reject(new Error("PagefindUI did not register on window"));
          }
        },
        { once: true },
      );
      script.addEventListener(
        "error",
        () => {
          assetPromise = null;
          reject(new Error(`Failed to load ${script.src}`));
        },
        { once: true },
      );
      document.head.appendChild(script);
    });

    return assetPromise;
  }

  function focusSearchInput(container) {
    window.requestAnimationFrame(() => {
      const input = container?.querySelector(".pagefind-ui__search-input");
      if (input && typeof input.focus === "function") {
        input.focus();
        const len = input.value.length;
        if (typeof input.setSelectionRange === "function") {
          input.setSelectionRange(len, len);
        }
      }
    });
  }

  function renderLoadError(container) {
    if (!container || container.querySelector(".pagefind-load-error")) {
      return;
    }
    const msg = document.createElement("p");
    msg.className = "pagefind-load-error";
    msg.textContent =
      "Search index could not be loaded. Try reloading the page or opening the Search page.";
    container.appendChild(msg);
  }

  async function mountUI(container, bundlePath, mode, initialQuery) {
    const PagefindUI = await loadPagefindAssets(bundlePath);
    const customOptions = window.PumpingPythonSearch?.uiOptions || {};
    const ui = new PagefindUI({
      showSubResults: true,
      showImages: false,
      ...customOptions,
      element: container,
      bundlePath,
    });

    document.dispatchEvent(
      new CustomEvent("pagefind:ui-ready", {
        detail: { mode, ui, container, bundlePath },
      }),
    );

    if (initialQuery && typeof ui.triggerSearch === "function") {
      ui.triggerSearch(initialQuery);
    }
    return ui;
  }

  async function ensureModalUI(dialog, modalMount, initialQuery) {
    if (modalUI) {
      if (initialQuery && typeof modalUI.triggerSearch === "function") {
        modalUI.triggerSearch(initialQuery);
      }
      focusSearchInput(modalMount);
      return modalUI;
    }

    const bundlePath = resolveBundlePath(dialog);
    try {
      modalUI = await mountUI(modalMount, bundlePath, "modal", initialQuery);
      focusSearchInput(modalMount);
      return modalUI;
    } catch (error) {
      console.error("[pagefind-search] Failed to initialize modal search", error);
      renderLoadError(modalMount);
      return null;
    }
  }

  function setupLightDismissFallback(dialog) {
    if ("closedBy" in HTMLDialogElement.prototype) {
      return;
    }

    const isOutsideDialog = (event) => {
      const rect = dialog.getBoundingClientRect();
      return (
        event.clientX < rect.left ||
        event.clientX > rect.right ||
        event.clientY < rect.top ||
        event.clientY > rect.bottom
      );
    };

    let pressedOutside = false;
    dialog.addEventListener("pointerdown", (event) => {
      pressedOutside = isOutsideDialog(event);
    });
    dialog.addEventListener("pointerup", (event) => {
      if (pressedOutside && isOutsideDialog(event)) {
        dialog.close();
      }
      pressedOutside = false;
    });
  }

  function init() {
    const dialog = document.getElementById(DIALOG_ID);
    const form = document.getElementById(SEARCHBOX_ID);
    const headerInput = document.getElementById(HEADER_INPUT_ID);
    const modalMount = document.getElementById(MODAL_MOUNT_ID);
    const inlineMount = document.querySelector(INLINE_SELECTOR);

    function openModal(initialQuery = "") {
      if (!dialog || !modalMount) {
        if (form) {
          form.submit();
        }
        return;
      }

      previousActiveElement = document.activeElement;
      if (!dialog.open) {
        dialog.showModal();
      }

      document.dispatchEvent(
        new CustomEvent("pagefind:modal-open", {
          detail: { dialog, query: initialQuery },
        }),
      );

      void ensureModalUI(dialog, modalMount, initialQuery);
    }

    function closeModal() {
      if (dialog && dialog.open) {
        dialog.close();
      }
    }

    if (dialog) {
      setupLightDismissFallback(dialog);

      dialog.addEventListener("close", () => {
        dialog.returnValue = "";
        if (
          document.activeElement === document.body &&
          previousActiveElement &&
          previousActiveElement.isConnected &&
          typeof previousActiveElement.focus === "function"
        ) {
          previousActiveElement.focus();
        }
        previousActiveElement = null;
        document.dispatchEvent(
          new CustomEvent("pagefind:modal-close", {
            detail: { dialog },
          }),
        );
      });
    }

    if (headerInput) {
      headerInput.addEventListener("click", (event) => {
        event.preventDefault();
        openModal(headerInput.value.trim());
      });
    }

    if (form) {
      form.addEventListener("submit", (event) => {
        event.preventDefault();
        openModal(headerInput ? headerInput.value.trim() : "");
      });
    }

    document.addEventListener("keydown", (event) => {
      if (
        (event.metaKey || event.ctrlKey) &&
        !event.altKey &&
        event.key.toLowerCase() === "k"
      ) {
        event.preventDefault();
        if (dialog && dialog.open) {
          focusSearchInput(modalMount);
        } else {
          openModal(headerInput ? headerInput.value.trim() : "");
        }
      }
    });

    if (inlineMount) {
      const initialQuery =
        new URLSearchParams(window.location.search).get("q") || "";
      const bundlePath = resolveBundlePath(inlineMount);
      void mountUI(inlineMount, bundlePath, "inline", initialQuery)
        .then((ui) => {
          inlineUI = ui;
          focusSearchInput(inlineMount);
        })
        .catch((error) => {
          console.error(
            "[pagefind-search] Failed to initialize inline search",
            error,
          );
          renderLoadError(inlineMount);
        });
    }

    const existingApi = window.PumpingPythonSearch || {};
    window.PumpingPythonSearch = {
      ...existingApi,
      openModal,
      closeModal,
      getBundlePath: () => resolveBundlePath(dialog || form || inlineMount),
      getDialog: () => dialog,
      getModalUI: () => modalUI,
      getInlineUI: () => inlineUI,
      uiOptions: existingApi.uiOptions || {},
    };
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init, { once: true });
  } else {
    init();
  }
})();
