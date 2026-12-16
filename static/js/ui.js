const refs = {};

export function initUI() {
  const ids = [
    "main-content",
    "quote-text",
    "quote-author",
    "quote-count",
    "new-quote-btn",
    "toast-region",
  ];

  for (const id of ids) {
    refs[id] = document.getElementById(id);
  }
}

export function showToast(message, type = "info") {
  if (!refs["toast-region"]) return;

  const toast = document.createElement("div");
  toast.className = `toast toast-${type}`;
  toast.textContent = message;
  refs["toast-region"].appendChild(toast);

  const regionChildren = refs["toast-region"].children;
  while (regionChildren.length > 3) {
    regionChildren[0].remove();
  }

  window.setTimeout(() => toast.remove(), 4200);
}

export function setButtonBusy(button, busy, busyLabel = "Loading…") {
  if (!button) return;

  if (busy) {
    if (!button.dataset.originalLabel) {
      button.dataset.originalLabel = button.innerHTML;
    }
    button.disabled = true;
    button.textContent = busyLabel;
    return;
  }

  if (button.dataset.originalLabel) {
    button.innerHTML = button.dataset.originalLabel;
    delete button.dataset.originalLabel;
  }
  button.disabled = false;
}

export function setQuoteCount(count) {
  refs["quote-count"].textContent = `${count} ${count === 1 ? "quote" : "quotes"} in the collection`;
}

export function renderQuote(quote) {
  const body = refs["quote-text"].closest("blockquote");
  if (body) {
    body.classList.remove("is-changing");
    void body.offsetWidth;
    body.classList.add("is-changing");
  }

  refs["quote-text"].textContent = `“${quote.text}”`;
  refs["quote-author"].textContent = `— ${quote.author}`;
}

export { refs };
