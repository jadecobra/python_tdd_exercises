(() => {
  "use strict";

  const SECTIONS = [
    "All",
    "Lessons",
    "Code & Solutions",
    "Exceptions",
    "Setup",
    "Basic Objects",
  ];

  function syncActivePill(buttons, activeSection) {
    for (const button of buttons) {
      const isActive = button.dataset.section === activeSection;
      button.setAttribute("aria-pressed", String(isActive));
      button.classList.toggle("is-active", isActive);
    }
  }

  function mountFilters(slot, ui) {
    if (!slot || !ui || slot.dataset.pagefindFiltersReady === "true") {
      return;
    }

    const group = document.createElement("div");
    group.className = "pagefind-filter-group";
    group.setAttribute("role", "group");
    group.setAttribute("aria-label", "Filter search results by section");

    const buttons = SECTIONS.map((section) => {
      const button = document.createElement("button");
      button.type = "button";
      button.className = "pagefind-filter-pill";
      button.dataset.section = section;
      button.textContent = section;
      button.setAttribute("aria-pressed", String(section === "All"));
      if (section === "All") {
        button.classList.add("is-active");
      }

      button.addEventListener("click", () => {
        syncActivePill(buttons, section);
        if (typeof ui.triggerFilters === "function") {
          ui.triggerFilters(section === "All" ? {} : { section: [section] });
        }
        button.focus({ preventScroll: true });
      });

      group.appendChild(button);
      return button;
    });

    slot.replaceChildren(group);
    slot.dataset.pagefindFiltersReady = "true";
    slot.hidden = false;
  }

  document.addEventListener("pagefind:ui-ready", (event) => {
    const detail = event?.detail || {};
    if (detail.mode !== "modal" || !detail.ui) {
      return;
    }
    const dialog =
      detail.container?.closest("#pagefind-search-dialog") ||
      document.getElementById("pagefind-search-dialog");
    const slot = dialog?.querySelector("[data-pagefind-filters]");
    mountFilters(slot, detail.ui);
  });
})();
