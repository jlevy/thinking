// The links remain ordinary glossary links until the browser can open a popover.
if (typeof HTMLElement.prototype.showPopover === "function") {
  const terms = [...document.querySelectorAll("a[data-edition-definition]")];
  const mobile = matchMedia("(max-width: 720px), (pointer: coarse)");
  const panel = document.createElement("span");
  panel.className = "edition-definition-preview";
  panel.id = "edition-definition-preview";
  panel.popover = "manual";
  panel.setAttribute("role", "group");
  const definition = panel.appendChild(document.createElement("span"));
  const fullEntry = panel.appendChild(document.createElement("a"));
  fullEntry.textContent = "Read the full entry";
  const close = panel.appendChild(document.createElement("button"));
  close.type = "button";
  close.textContent = "Close";

  terms[0]?.after(panel);

  let trigger;
  let timer;
  let restoringFocus = false;

  function hide(restoreFocus = false) {
    clearTimeout(timer);
    if (!trigger) return;
    const previous = trigger;
    trigger = undefined;
    previous.setAttribute("aria-expanded", "false");
    panel.hidePopover();
    if (restoreFocus) {
      restoringFocus = true;
      previous.focus({preventScroll: true});
      restoringFocus = false;
    }
  }

  function show(term) {
    clearTimeout(timer);
    if (trigger === term) return;
    hide();
    trigger = term;
    panel.setAttribute("aria-label", `Definition of ${term.dataset.editionTerm}`);
    definition.replaceChildren(...term.dataset.editionDefinition.split("**").map((part, index) => {
      if (index % 2 === 0) return document.createTextNode(part);
      const definedTerm = document.createElement("strong");
      definedTerm.textContent = part;
      return definedTerm;
    }));
    fullEntry.href = term.href;
    term.after(panel);
    panel.style.removeProperty("left");
    panel.style.removeProperty("top");
    panel.showPopover();
    term.setAttribute("aria-expanded", "true");

    if (!mobile.matches) {
      const anchor = term.getBoundingClientRect();
      const width = panel.offsetWidth;
      const height = panel.offsetHeight;
      const below = anchor.bottom + 8;
      const above = anchor.top - height - 8;
      const left = Math.min(Math.max(anchor.left, 10), innerWidth - width - 10);
      panel.style.left = `${left}px`;
      panel.style.top = `${below + height + 10 <= innerHeight ? below : Math.max(10, above)}px`;
    }
  }

  function scheduleHide() {
    clearTimeout(timer);
    timer = setTimeout(() => {
      if (!trigger?.matches(":hover, :focus") && !panel.matches(":hover, :focus-within")) hide();
    }, 180);
  }

  for (const term of terms) {
    term.setAttribute("aria-controls", panel.id);
    term.setAttribute("aria-expanded", "false");
    term.addEventListener("pointerenter", event => {
      if (event.pointerType === "mouse") show(term);
    });
    term.addEventListener("pointerleave", scheduleHide);
    term.addEventListener("focus", () => {
      if (!restoringFocus && term.matches(":focus-visible")) show(term);
    });
    term.addEventListener("blur", scheduleHide);
    // WebKit can skip links in sequential navigation with default keyboard settings.
    term.addEventListener("keydown", event => {
      if (event.key === "Tab" && !event.shiftKey && trigger === term) {
        event.preventDefault();
        fullEntry.focus();
      }
    });
    term.addEventListener("click", event => {
      if (event.button || event.metaKey || event.ctrlKey || event.shiftKey || event.altKey) return;
      if (event.detail > 0 && (event.pointerType === "touch" || mobile.matches)) {
        event.preventDefault();
        show(term);
        fullEntry.focus({preventScroll: true});
      }
    });
  }

  panel.addEventListener("pointerleave", scheduleHide);
  panel.addEventListener("focusout", scheduleHide);
  fullEntry.addEventListener("keydown", event => {
    if (event.key === "Tab" && event.shiftKey && trigger) {
      event.preventDefault();
      trigger.focus();
    }
  });
  close.addEventListener("click", () => hide(true));
  document.addEventListener("pointerdown", event => {
    if (trigger && !panel.contains(event.target) && !trigger.contains(event.target)) hide();
  });
  document.addEventListener("keydown", event => {
    if (event.key === "Escape" && trigger) {
      event.preventDefault();
      hide(panel.contains(document.activeElement));
    }
  });
  window.addEventListener("resize", () => hide());
}
