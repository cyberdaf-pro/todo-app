/**
 * Presentation-tier API service.
 *
 * Single Responsibility: wraps all HTTP communication with the backend.
 * The React components never touch fetch() directly.
 */

const BASE = "/api/todos";

async function handleResponse(res) {
  if (res.status === 204) return null;
  const data = await res.json();
  if (!res.ok) throw new Error(data.error ?? `HTTP ${res.status}`);
  return data;
}

export const fetchAll = () => fetch(BASE).then(handleResponse);

export const create = (title) =>
  fetch(BASE, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify({ title }),
  }).then(handleResponse);

export const update = (id, fields) =>
  fetch(`${BASE}/${id}`, {
    method: "PUT",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(fields),
  }).then(handleResponse);

export const toggle = (id) =>
  fetch(`${BASE}/${id}/toggle`, { method: "PATCH" }).then(handleResponse);

export const remove = (id) =>
  fetch(`${BASE}/${id}`, { method: "DELETE" }).then(handleResponse);
