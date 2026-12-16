import { api } from "./api.js";
import { initUI, refs, renderQuote, setButtonBusy, setQuoteCount, showToast } from "./ui.js";

const state = {
  currentQuote: null,
  busy: false,
};

function errorMessage(error) {
  return error?.message || "Something went wrong. Please try again.";
}

async function loadRandomQuote() {
  const quote = await api.getRandomQuote(state.currentQuote?.id ?? null);
  state.currentQuote = quote;
  renderQuote(quote);
}

async function initialize() {
  initUI();
  refs["new-quote-btn"].addEventListener("click", handleNewQuote);
  setButtonBusy(refs["new-quote-btn"], true, "Loading…");

  try {
    const quotes = await api.listQuotes();
    setQuoteCount(quotes.length);
    await loadRandomQuote();
  } catch (error) {
    refs["quote-text"].textContent = "Could not load quotes.";
    refs["quote-author"].textContent = "";
    showToast(errorMessage(error), "error");
  } finally {
    setButtonBusy(refs["new-quote-btn"], false);
  }
}

async function handleNewQuote() {
  if (state.busy) return;

  state.busy = true;
  setButtonBusy(refs["new-quote-btn"], true, "Loading…");

  try {
    await loadRandomQuote();
  } catch (error) {
    showToast(errorMessage(error), "error");
  } finally {
    state.busy = false;
    setButtonBusy(refs["new-quote-btn"], false);
  }
}

initialize();
