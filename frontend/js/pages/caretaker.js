import { apiFetch } from "../core/api.js";
import { guardRoute } from "../core/router.js";
import { initNavbar } from "../components/navbar.js";
import { renderStatusBadge } from "../components/badges.js";

guardRoute("caretaker");
initNavbar();

async function initFormDropdowns() {
  const [institutions, amenities] = await Promise.all([
    apiFetch("/institutions"),
    apiFetch("/amenities"),
  ]);

  document.getElementById("ct-institution").innerHTML = institutions
    .map((i) => `<option value="${i.institution_id}">${i.institution_name} (${i.location})</option>`)
    .join("");

  document.getElementById("ct-amenities-list").innerHTML = amenities
    .map(
      (a) => `
      <label class="flex items-center gap-2 cursor-pointer">
        <input type="checkbox" name="amenity_ids" value="${a.amenity_id}" class="accent-[#781228]" />
        <span>${a.amenity_name}</span>
      </label>`
    )
    .join("");
}

async function loadMyProperties() {
  const items = await apiFetch("/caretaker/accommodations");
  const tbody = document.getElementById("ct-properties-body");

  tbody.innerHTML = items
    .map(
      (a) => `
      <tr>
        <td class="py-3.5 font-semibold">${a.accommodation_name}</td>
        <td class="py-3.5 text-gray-600">${a.location}</td>
        <td class="py-3.5 capitalize">${a.room_type.replace("_", " ")}</td>
        <td class="py-3.5">
          <input type="number" step="0.01" min="1" value="${a.monthly_rent}" id="rent-${a.accommodation_id}"
            class="w-28 border border-gray-200 rounded-lg px-2 py-1 text-xs" />
        </td>
        <td class="py-3.5">
          <input type="number" min="0" value="${a.available_rooms}" id="rooms-${a.accommodation_id}"
            class="w-16 border border-gray-200 rounded-lg px-2 py-1 text-xs" />
        </td>
        <td class="py-3.5">${renderStatusBadge(a.approval_status)}</td>
        <td class="py-3.5">
          <button data-save-prop="${a.accommodation_id}" class="text-xs font-semibold text-[#781228] hover:underline">
            Save Changes
          </button>
        </td>
      </tr>`
    )
    .join("");

  tbody.querySelectorAll("[data-save-prop]").forEach((btn) =>
    btn.addEventListener("click", async () => {
      const id = btn.getAttribute("data-save-prop");
      const monthly_rent = Number(document.getElementById(`rent-${id}`).value);
      const available_rooms = Number(document.getElementById(`rooms-${id}`).value);

      if (monthly_rent <= 0 || available_rooms < 0) {
        alert("Monthly rent must be > 0 and rooms cannot be negative.");
        return;
      }

      await apiFetch(`/accommodations/${id}`, {
        method: "PATCH",
        body: JSON.stringify({ monthly_rent, available_rooms }),
      });
      alert("Property rate and room availability updated!");
    })
  );
}

async function loadStudentRequests() {
  const requests = await apiFetch("/caretaker/requests");
  const tbody = document.getElementById("ct-requests-body");

  tbody.innerHTML = requests
    .map(
      (r) => `
      <tr>
        <td class="py-3.5 font-semibold">${r.student_name}</td>
        <td class="py-3.5 text-gray-600">${r.accommodation_name}</td>
        <td class="py-3.5 capitalize">${r.request_type}</td>
        <td class="py-3.5 text-gray-600">${r.preferred_date || "Flexible"}</td>
        <td class="py-3.5">${renderStatusBadge(r.request_status)}</td>
        <td class="py-3.5 space-x-2">
          <button data-req-id="${r.request_id}" data-status="approved" class="text-xs font-semibold text-emerald-700 hover:underline">Approve</button>
          <button data-req-id="${r.request_id}" data-status="rejected" class="text-xs font-semibold text-red-700 hover:underline">Reject</button>
        </td>
      </tr>`
    )
    .join("");

  tbody.querySelectorAll("[data-req-id]").forEach((btn) =>
    btn.addEventListener("click", async () => {
      const id = btn.getAttribute("data-req-id");
      const request_status = btn.getAttribute("data-status");
      await apiFetch(`/requests/${id}/status`, {
        method: "PATCH",
        body: JSON.stringify({ request_status }),
      });
      loadStudentRequests();
    })
  );
}

document.getElementById("ct-create-form")?.addEventListener("submit", async (e) => {
  e.preventDefault();
  const amenity_ids = Array.from(document.querySelectorAll('input[name="amenity_ids"]:checked')).map((cb) =>
    Number(cb.value)
  );

  try {
    await apiFetch("/accommodations", {
      method: "POST",
      body: JSON.stringify({
        institution_id: Number(document.getElementById("ct-institution").value),
        accommodation_name: document.getElementById("ct-name").value.trim(),
        location: document.getElementById("ct-location").value.trim(),
        room_type: document.getElementById("ct-room-type").value,
        monthly_rent: Number(document.getElementById("ct-rent").value),
        available_rooms: Number(document.getElementById("ct-rooms").value),
        description: document.getElementById("ct-desc").value.trim() || null,
        amenity_ids,
      }),
    });
    e.target.reset();
    alert("Property submitted for System Administrator vetting!");
    loadMyProperties();
  } catch (err) {
    alert(err.message);
  }
});

document.querySelectorAll(".ct-nav").forEach((btn) => {
  btn.addEventListener("click", () => {
    const tab = btn.getAttribute("data-tab");
    document.querySelectorAll(".ct-section").forEach((s) => s.classList.add("hidden"));
    document.getElementById(`tab-${tab}`)?.classList.remove("hidden");

    document.querySelectorAll(".ct-nav").forEach((n) => n.classList.remove("bg-[#F9EFF1]", "text-[#781228]", "font-semibold"));
    btn.classList.add("bg-[#F9EFF1]", "text-[#781228]", "font-semibold");

    if (tab === "properties") loadMyProperties();
    if (tab === "requests") loadStudentRequests();
  });
});

initFormDropdowns();
loadMyProperties();