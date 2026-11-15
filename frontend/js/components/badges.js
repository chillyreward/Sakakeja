export function renderStatusBadge(status) {
  const key = String(status).toLowerCase();
  const palette = {
    approved: "bg-emerald-100 text-emerald-700",
    active: "bg-emerald-100 text-emerald-700",
    rejected: "bg-red-100 text-red-700",
    suspended: "bg-red-100 text-red-700",
    removed: "bg-red-100 text-red-700",
    cancelled: "bg-gray-200 text-gray-700",
    pending: "bg-amber-100 text-amber-700",
  };
  const cls = palette[key] || "bg-gray-100 text-gray-700";
  return `<span class="px-2.5 py-1 rounded-full text-xs font-semibold capitalize ${cls}">${status}</span>`;
}