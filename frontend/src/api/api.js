
const API_URL = (import.meta.env.VITE_API_URL || "http://127.0.0.1:8050").replace(/\/+$/, "") + "/api/v1";

export async function apiRequest(endpoint, options = {}) {
  const response = await fetch(`${API_URL}${endpoint}`, options);

  if (!response.ok) {
    throw new Error(
      `Erro HTTP ${response.status}`
    );
  }

  return response.json();
}

export function apiGet(endpoint, options = {}) {
  return apiRequest(endpoint, options);
}
