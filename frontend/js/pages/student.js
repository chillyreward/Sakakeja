import { apiFetch } from "../core/api.js";
import { guardRoute } from "../core/router.js";
import { initNavbar } from "../components/navbar.js";

guardRoute("student");
initNavbar();

const ROOM_LABELS = {
  single: "Single Room",
  shared: "Shared Room",
  studio: "Studio",
  one_bedroom: "One Bedroom",
  other: "Other",
};

async function fetchListings() {
  const q = document.getElementById("search-query").value.trim();
  const roomType = document.getElementById("search-room-type").value;
  const maxRent = document.getElementById("search-max-rent").value;

  const params = new URLSearchParams();
  if (q) params.append("q", q);
  if (roomType) params.append("room_type", roomType);
  if (maxRent) params.append("max_rent", maxRent);

  const items = await apiFetch(`/accommodations?${params.toString()}`);
  const grid = document.getElementById("accommodations-grid");

  if (!items.length) {
    grid.innerHTML = `<p class="text-sm text-gray-500 col-span-3">No verified accommodations match your search criteria.</p>`;
    return;
  }

  grid.innerHTML = items
    .map((item) => {
      const rent = Number(item.monthly_rent).toLocaleString("en-KE", { minimumFractionDigits: 2 });
      const amenitiesHtml = (item.amenities || [])
        .map((a) => `<span class="text-[10px] bg-gray-100 text-gray-600 px-2 py-0.5 rounded-md">${a.amenity_name}</span>`)
        .join("");

      return `
        <div class="bg-white rounded-2xl border border-gray-100 p-5 shadow-sm flex flex-col justify-between">
          <div>
            <div class="flex justify-between items-start mb-2">
              <span class="text-[11px] font-bold uppercase tracking-wider px-2.5 py-1 rounded-full bg-pink-50 text-[#781228]">
                ${ROOM_LABELS[item.room_type] || item.room_type}
              </span>
              <span class="text-xs text-gray-500">${item.available_rooms} rooms available</span>
            </div>
            <h4 class="font-bold text-base mt-2">${item.accommodation_name}</h4>
            <p class="text-xs text-gray-500 mt-0.5">📍 ${item.location}</p>
            <p class="text-xs text-gray-600 mt-2.5 line-clamp-2">${item.description || "Verified student housing near campus."}</p>
            <div class="flex flex-wrap gap-1.5 mt-3">${amenitiesHtml}</div>
          </div>
          <div class="mt-5 pt-4 border-t border-gray-100 flex items-center justify-between">
            <div>
              <p class="text-[11px] text-gray-400">Monthly Rent</p>
              <p class="font-bold text-sm text-[#781228]">KES ${rent}</p>
            </div>
            <button data-book-id="${item.accommodation_id}" data-book-name="${item.accommodation_name}"
              ${item.available_rooms === 0 ? "disabled" : ""}
              class="bg-[#231B1D] hover:bg-[#781228] disabled:bg-gray-300 text-white text-xs font-semibold px-4 py-2 rounded-xl transition">
              ${item.available_rooms === 0 ? "Full" : "Book / View"}
            </button>
          </div>
        </div>`;
    })
    .join("");

  grid.querySelectorAll("[data-book-id]").forEach((btn) =>
    btn.addEventListener("click", () => {
      document.getElementById("modal-acc-id").value = btn.getAttribute("data-book-id");
      document.getElementById("modal-title").textContent = `Request: ${btn.getAttribute("data-book-name")}`;
      document.getElementById("booking-modal").classList.remove("hidden");
    })
  );
}

document.getElementById("search-form")?.addEventListener("submit", (e) => {
  e.preventDefault();
  fetchListings();
});

document.getElementById("close-modal")?.addEventListener("click", () => {
  document.getElementById("booking-modal").classList.add("hidden");
});

document.getElementById("booking-form")?.addEventListener("submit", async (e) => {
  e.preventDefault();
  const preferredDate = document.getElementById("modal-date").value || null;

  try {
    await apiFetch("/requests", {
      method: "POST",
      body: JSON.stringify({
        accommodation_id: Number(document.getElementById("modal-acc-id").value),
        request_type: document.getElementById("modal-req-type").value,
        preferred_date: preferredDate,
        preferred_time: preferredDate,
        message: document.getElementById("modal-message").value.trim() || null,
        request_status: "pending",
      }),
    });
    document.getElementById("booking-modal").classList.add("hidden");
    e.target.reset();
    alert("Your viewing/booking request has been submitted!");
  } catch (err) {
    alert(err.message);
  }
});

fetchListings();