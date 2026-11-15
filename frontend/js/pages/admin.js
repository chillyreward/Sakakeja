import { apiFetch } from "../core/api.js";
import { guardRoute } from "../core/router.js";
import { initNavbar } from "../components/navbar.js";
import { renderStatusBadge } from "../components/badges.js";

guardRoute("admin");
initNavbar();

async function loadDashboard() {
  const data = await apiFetch("/admin/dashboard");
  document.getElementById("kpi-users").textContent = data.total_users.toLocaleString();
  document.getElementById("kpi-pending").textContent = data.pending_accommodations.toLocaleString();
  document.getElementById("kpi-active").textContent = data.active_listings.toLocaleString();
  document.getElementById("kpi-institutions").textContent = data.total_institutions.toLocaleString();

  document.getElementById("recent-activity-body").innerHTML = data.recent_activity
    .map(
      (r) => `
      <tr>
        <td class="py-3.5 font-semibold">REQ-${String(r.request_id).padStart(3, "0")}</td>
        <td class="py-3.5 text-gray-600">${r.full_name}</td>
        <td class="py-3.5 text-gray-600">${r.accommodation_name}</td>
        <td class="py-3.5 text-gray-600 capitalize">${r.request_type}</td>
        <td class="py-3.5">${renderStatusBadge(r.request_status)}</td>
      </tr>`
    )
    .join("");
}

async function loadUsers(role = "all") {
  const users = await apiFetch(`/admin/users?role=${role}`);
  const tbody = document.getElementById("users-table-body");

  tbody.innerHTML = users
    .map(
      (u) => `
      <tr>
        <td class="py-3.5 font-semibold">USR-${String(u.user_id).padStart(3, "0")}</td>
        <td class="py-3.5">${u.full_name}</td>
        <td class="py-3.5 text-gray-600">${u.email}</td>
        <td class="py-3.5 text-gray-600">${u.phone_number}</td>
        <td class="py-3.5 capitalize">${u.role}</td>
        <td class="py-3.5">${renderStatusBadge(u.account_status)}</td>
        <td class="py-3.5">
          <button data-toggle-user="${u.user_id}" class="text-xs font-semibold text-[#781228] hover:underline">
            ${u.account_status === "active" ? "Suspend" : "Activate"}
          </button>
        </td>
      </tr>`
    )
    .join("");

  tbody.querySelectorAll("[data-toggle-user]").forEach((btn) =>
    btn.addEventListener("click", async () => {
      await apiFetch(`/admin/users/${btn.getAttribute("data-toggle-user")}/status`, { method: "PATCH" });
      loadUsers(role);
    })
  );
}

async function loadAccommodations(status = "all") {
  const items = await apiFetch(`/admin/accommodations?status=${status}`);
  const tbody = document.getElementById("accommodations-table-body");

  tbody.innerHTML = items
    .map(
      (a) => `
      <tr>
        <td class="py-3.5 font-semibold">${a.accommodation_name}</td>
        <td class="py-3.5 text-gray-600">${a.location}</td>
        <td class="py-3.5 capitalize">${a.room_type.replace("_", " ")}</td>
        <td class="py-3.5 font-medium">KES ${Number(a.monthly_rent).toLocaleString()}</td>
        <td class="py-3.5">${a.available_rooms}</td>
        <td class="py-3.5">${renderStatusBadge(a.approval_status)}</td>
        <td class="py-3.5 space-x-2">
          <button data-review="${a.accommodation_id}" data-decision="approved" class="text-xs font-semibold text-emerald-700 hover:underline">Approve</button>
          <button data-review="${a.accommodation_id}" data-decision="rejected" class="text-xs font-semibold text-amber-700 hover:underline">Reject</button>
          <button data-review="${a.accommodation_id}" data-decision="removed" class="text-xs font-semibold text-red-700 hover:underline">Remove</button>
        </td>
      </tr>`
    )
    .join("");

  tbody.querySelectorAll("[data-review]").forEach((btn) =>
    btn.addEventListener("click", async () => {
      const accommodation_id = btn.getAttribute("data-review");
      const decision = btn.getAttribute("data-decision");
      const review_notes = prompt(`Optional review notes for "${decision}":`) || "";

      await apiFetch(`/admin/accommodations/${accommodation_id}/review`, {
        method: "POST",
        body: JSON.stringify({ decision, review_notes }),
      });
      loadAccommodations(status);
      loadDashboard();
    })
  );
}

async function loadInstitutions() {
  const list = await apiFetch("/institutions");
  document.getElementById("institutions-table-body").innerHTML = list
    .map(
      (i) => `
      <tr>
        <td class="py-3.5 font-semibold">${i.institution_id}</td>
        <td class="py-3.5">${i.institution_name}</td>
        <td class="py-3.5 text-gray-600">${i.location}</td>
        <td class="py-3.5 capitalize">${i.institution_type}</td>
      </tr>`
    )
    .join("");
}

document.getElementById("add-institution-form")?.addEventListener("submit", async (e) => {
  e.preventDefault();
  try {
    await apiFetch("/institutions", {
      method: "POST",
      body: JSON.stringify({
        institution_name: document.getElementById("inst-name").value.trim(),
        location: document.getElementById("inst-location").value.trim(),
        institution_type: document.getElementById("inst-type").value,
      }),
    });
    e.target.reset();
    loadInstitutions();
    loadDashboard();
  } catch (err) {
    alert(err.message);
  }
});

document.querySelectorAll(".admin-nav").forEach((btn) => {
  btn.addEventListener("click", () => {
    const view = btn.getAttribute("data-view");
    document.querySelectorAll(".admin-section").forEach((sec) => sec.classList.add("hidden"));
    document.getElementById(`view-${view}`)?.classList.remove("hidden");

    document.querySelectorAll(".admin-nav").forEach((n) => n.classList.remove("bg-white/15", "font-semibold"));
    btn.classList.add("bg-white/15", "font-semibold");

    if (view === "dashboard") loadDashboard();
    if (view === "users") loadUsers();
    if (view === "accommodations") loadAccommodations();
    if (view === "institutions") loadInstitutions();
  });
});

document.getElementById("filter-user-role")?.addEventListener("change", (e) => loadUsers(e.target.value));
document.getElementById("filter-acc-status")?.addEventListener("change", (e) => loadAccommodations(e.target.value));

loadDashboard();