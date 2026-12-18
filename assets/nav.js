// Responsive site navbar + progressive popover detection + print button.
if (!Object.hasOwn(HTMLElement.prototype, "popover")) {
  import("https://unpkg.com/@oddbird/popover-polyfill@latest/dist/popover.min.js").catch(() => {});
}

document.addEventListener("DOMContentLoaded", () => {
  const header = document.querySelector(".site-header");
  const inner = header?.querySelector(".header-inner");
  const menu = document.getElementById("site-menu");

  if (header && inner && menu) {
    let lastCollapsedWidth = 0;
    let isWide = false;
    let rafId = 0;

    const syncNavbar = () => {
      const wasOpen = !isWide && menu.matches(":popover-open");
      header.classList.add("is-measuring");

      // Measure natural inline width with inline mode active only if already wide or header grew.
      const headerWidth = header.getBoundingClientRect().width;
      if (!isWide && headerWidth <= lastCollapsedWidth) {
        header.classList.remove("is-measuring");
        return;
      }

      header.classList.add("is-wide");
      menu.removeAttribute("popover");
      const fits = inner.scrollWidth <= inner.clientWidth + 1;

      if (fits) {
        isWide = true;
      } else {
        isWide = false;
        lastCollapsedWidth = headerWidth;
        header.classList.remove("is-wide");
        menu.setAttribute("popover", "auto");
        if (wasOpen && typeof menu.showPopover === "function") {
          try {
            menu.showPopover();
          } catch {
            // Ignore if top layer rejected during resize.
          }
        }
      }

      cancelAnimationFrame(rafId);
      rafId = requestAnimationFrame(() => {
        header.classList.remove("is-measuring");
      });
    };

    // Close collapsed mobile popover when clicking an in-page hash link.
    menu.addEventListener("click", (event) => {
      const link = event.target.closest("a[href]");
      if (!link || isWide) return;
      const href = link.getAttribute("href") || "";
      if (href.startsWith("#") && typeof menu.hidePopover === "function") {
        try {
          menu.hidePopover();
        } catch {
          // Ignore if already closed.
        }
      }
    });

    if (typeof ResizeObserver === "function") {
      const ro = new ResizeObserver(() => syncNavbar());
      ro.observe(header);
      ro.observe(menu);
    } else {
      window.addEventListener("resize", syncNavbar);
    }
    syncNavbar();
  }

  for (const btn of document.querySelectorAll("[data-print-btn]")) {
    btn.addEventListener("click", () => window.print());
  }
});
