const API_BASE = "/api";

export class ApiError extends Error {
  constructor(message, { status = null, details = null } = {}) {
    super(message);
    this.name = "ApiError";
    this.status = status;
    this.details = details;
  }
}

function describeError(detail, status) {
  if (typeof detail === "string" && detail.trim()) {
    return detail;
  }

  if (Array.isArray(detail) && detail.length > 0) {
    const first = detail[0];
    if (first && typeof first.msg === "string") {
      const location = Array.isArray(first.loc)
        ? first.loc.filter((part) => part !== "body").join(".")
        : "";
      return location ? `${location}: ${first.msg}` : first.msg;
    }
    if (typeof first === "string") {
      return first;
    }
  }

  if (detail && typeof detail === "object") {
    if (typeof detail.message === "string") return detail.message;
    if (typeof detail.error === "string") return detail.error;
  }

  return `Request failed with status ${status}`;
}

async function request(path, { method = "GET" } = {}) {
  let response;
  try {
    response = await fetch(`${API_BASE}${path}`, {
      method,
      headers: { Accept: "application/json" },
    });
  } catch {
    throw new ApiError(
      "Could not connect to the server. Make sure the FastAPI app is running.",
    );
  }

  let payload = null;
  let parsedJson = false;
  const text = await response.text();
  const contentType = response.headers.get("content-type") || "";

  if (text && contentType.includes("application/json")) {
    try {
      payload = JSON.parse(text);
      parsedJson = true;
    } catch {
      payload = null;
    }
  }

  if (!response.ok) {
    const detail =
      parsedJson && payload && typeof payload === "object" ? payload.detail : null;
    throw new ApiError(describeError(detail, response.status), {
      status: response.status,
      details: payload,
    });
  }

  return payload;
}

export const api = {
  health: () => request("/health"),

  listQuotes: () => request("/quotes"),

  getQuote: (quoteId) => request(`/quotes/${quoteId}`),

  getRandomQuote: (excludeId = null) =>
    request(excludeId ? `/quotes/random?exclude_id=${excludeId}` : "/quotes/random"),
};
