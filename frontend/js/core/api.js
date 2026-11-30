import { Store } from "./store.js";
import { handleMockRequest } from "./mockData.js";

const API_BASE = "http://localhost:8000/api";
const USE_MOCK_FALLBACK = false; // Live Python + MySQL backend is active

export async function apiFetch(endpoint, options = {}) {
  const controller = new AbortController();
  const timeoutId = setTimeout(() => controller.abort(), 3000); // NFR: < 3s response

  try {
    const response = await fetch(`${API_BASE}${endpoint}`, {
      ...options,
      signal: controller.signal,
      headers: {
        "Content-Type": "application/json",
        ...(Store.getToken() ? { Authorization: `Bearer ${Store.getToken()}` } : {}),
        ...(options.headers || {}),
      },
    });

    if (response.status === 401) {
      Store.clear();
      window.location.replace("./index.html");
      return;
    }

    if (!response.ok) {
      const err = await response.json().catch(() => ({}));
      throw new Error(err.detail || `Request failed (${response.status})`);
    }

    return await response.json();
  } catch (err) {
    // Automatically use seeded dummy database when backend server is offline
    if (USE_MOCK_FALLBACK && (err.name === "TypeError" || err.name === "AbortError")) {
      return handleMockRequest(endpoint, options);
    }
    throw err;
  } finally {
    clearTimeout(timeoutId);
  }
}