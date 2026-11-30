import { apiFetch } from "../core/api.js";
import { guardRoute } from "../core/router.js";
import { initNavbar } from "../components/navbar.js";
import { renderStatusBadge } from "../components/badges.js";

guardRoute("student");
initNavbar();

const ROOM_LABELS = {
  single: "Single Room",
  shared: "Shared Room",
  studio: "Studio",
  one_bedroom: "One Bedroom",
  other: "Other",
};

// --- Local Storage Helpers for Saved & Recently Viewed Hostels ---
function getSavedIds() {
  try {
    return JSON.parse(localStorage.getItem("sakakeja_saved_ids") || "[]");
  } catch {
    return [];
  }
}

function toggleSaveId(id) {
  let ids = getSavedIds();
  if (ids.includes(id)) {
    ids = ids.filter((x) => x !== id);
  } else {
    ids.push(id);
  }
  localStorage.setItem("sakakeja_saved_ids", JSON.stringify(ids));
  updateBadges();
  return ids.includes(id);
}

function getRecentIds() {
  try {
    return JSON.parse(localStorage.getItem("sakakeja_recent_ids") || "[]");
  } catch {
    return [];
  }
}

function addRecentId(id) {
  let ids = getRecentIds().filter((x) => x !== id);
  ids.unshift(id);
  if (ids.length > 10) ids = ids.slice(0, 10);
  localStorage.setItem("sakakeja_recent_ids", JSON.stringify(ids));
}

function updateBadges() {
  const savedBadge = document.getElementById("saved-count-badge");
  if (savedBadge) savedBadge.textContent = getSavedIds().length;
}

let cachedAccommodations = [];

// --- Accommodation Card Renderer ---
function renderAccommodationCard(item) {
  const rent = Number(item.monthly_rent).toLocaleString("en-KE", { minimumFractionDigits: 2 });
  const isSaved = getSavedIds().includes(item.accommodation_id);
  const amenitiesHtml = (item.amenities || [])
    .map((a) => `<span class="text-[10px] bg-gray-100 text-gray-600 px-2 py-0.5 rounded-md">${a.amenity_name}</span>`)
    .join("");

  return `
    <div class="bg-white rounded-2xl border border-gray-100 p-5 shadow-sm flex flex-col justify-between hover:shadow-md transition">
      <div>
        <div class="flex justify-between items-start mb-2">
          <span class="text-[11px] font-bold uppercase tracking-wider px-2.5 py-1 rounded-full bg-pink-50 text-[#781228]">
            ${ROOM_LABELS[item.room_type] || item.room_type}
          </span>
          <button data-save-btn="${item.accommodation_id}" title="${isSaved ? 'Remove from Saved' : 'Save Hostel'}" class="text-base p-1 hover:scale-110 transition">
            ${isSaved ? '❤️' : '🤍'}
          </button>
        </div>
        <h4 class="font-bold text-base mt-2">${item.accommodation_name}</h4>
        <p class="text-xs text-gray-500 mt-0.5">📍 ${item.location} ${item.institution_name ? '· near ' + item.institution_name : ''}</p>
        <p class="text-xs text-gray-600 mt-2.5 line-clamp-2">${item.description || "Verified student housing near campus."}</p>
        <div class="flex flex-wrap gap-1.5 mt-3">${amenitiesHtml}</div>
      </div>
      <div class="mt-5 pt-4 border-t border-gray-100 flex items-center justify-between">
        <div>
          <p class="text-[11px] text-gray-400">${item.available_rooms} rooms left</p>
          <p class="font-bold text-sm text-[#781228]">KES ${rent}</p>
        </div>
        <button data-book-id="${item.accommodation_id}" data-book-name="${item.accommodation_name}"
          ${item.available_rooms === 0 ? "disabled" : ""}
          class="bg-[#231B1D] hover:bg-[#781228] disabled:bg-gray-300 text-white text-xs font-semibold px-4 py-2 rounded-xl transition">
          ${item.available_rooms === 0 ? "Full" : "Book / View"}
        </button>
      </div>
    </div>`;
}

function attachCardListeners(container) {
  // Save / Bookmark listener
  container.querySelectorAll("[data-save-btn]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const id = Number(btn.getAttribute("data-save-btn"));
      const saved = toggleSaveId(id);
      btn.textContent = saved ? "❤️" : "🤍";
      btn.title = saved ? "Remove from Saved" : "Save Hostel";
    });
  });

  // Book / View modal trigger
  container.querySelectorAll("[data-book-id]").forEach((btn) => {
    btn.addEventListener("click", () => {
      const accId = Number(btn.getAttribute("data-book-id"));
      addRecentId(accId); // track recently viewed
      document.getElementById("modal-acc-id").value = accId;
      document.getElementById("modal-title").textContent = `Request: ${btn.getAttribute("data-book-name")}`;
      document.getElementById("booking-modal").classList.remove("hidden");
    });
  });
}

// --- 1. OVERVIEW: Fetch Listings from MySQL ---
async function fetchListings() {
  const q = document.getElementById("search-query").value.trim();
  const roomType = document.getElementById("search-room-type").value;
  const maxRent = document.getElementById("search-max-rent").value;

  const params = new URLSearchParams();
  if (q) params.append("q", q);
  if (roomType) params.append("room_type", roomType);
  if (maxRent) params.append("max_rent", maxRent);

  const grid = document.getElementById("accommodations-grid");
  grid.innerHTML = `<p class="text-sm text-gray-400 col-span-3 py-6">Loading verified hostels from database...</p>`;

  try {
    const items = await apiFetch(`/accommodations?${params.toString()}`);
    cachedAccommodations = items;

    if (!items.length) {
      grid.innerHTML = `<p class="text-sm text-gray-500 col-span-3 py-6">No verified accommodations match your search criteria.</p>`;
      return;
    }

    grid.innerHTML = items.map(renderAccommodationCard).join("");
    attachCardListeners(grid);
  } catch (err) {
    grid.innerHTML = `<p class="text-sm text-red-500 col-span-3">Failed to load accommodations: ${err.message}</p>`;
  }
}

// --- 2. SAVED HOSTELS TAB ---
function loadSavedHostels() {
  const savedIds = getSavedIds();
  const grid = document.getElementById("saved-accommodations-grid");
  const savedItems = cachedAccommodations.filter((a) => savedIds.includes(a.accommodation_id));

  if (!savedItems.length) {
    grid.innerHTML = `
      <div class="col-span-3 bg-white border border-gray-100 rounded-2xl p-8 text-center space-y-2 shadow-sm">
        <p class="text-3xl">🤍</p>
        <p class="font-bold text-base text-gray-700">No saved hostels yet</p>
        <p class="text-xs text-gray-500">Click the heart icon on any accommodation card to bookmark it here for quick review!</p>
      </div>`;
    return;
  }

  grid.innerHTML = savedItems.map(renderAccommodationCard).join("");
  attachCardListeners(grid);
}

// --- 3. MESSAGES & INQUIRIES TAB ---
async function loadStudentRequests() {
  const tbody = document.getElementById("student-requests-body");
  tbody.innerHTML = `<tr><td colspan="5" class="py-4 text-center text-gray-400 text-xs">Loading your inquiries...</td></tr>`;

  try {
    const requests = await apiFetch("/student/requests");
    const badge = document.getElementById("requests-count-badge");
    if (badge) badge.textContent = requests.length;

    if (!requests.length) {
      tbody.innerHTML = `<tr><td colspan="5" class="py-6 text-center text-gray-500 text-xs">You have not submitted any viewing or booking requests yet. Browse hostels and click "Book / View" to schedule a visit!</td></tr>`;
      return;
    }

    tbody.innerHTML = requests
      .map(
        (r) => `
        <tr>
          <td class="py-3.5 font-semibold">${r.accommodation_name}</td>
          <td class="py-3.5 capitalize text-gray-600">${r.request_type}</td>
          <td class="py-3.5 text-gray-600">${r.preferred_date || "Flexible"}</td>
          <td class="py-3.5 text-gray-500 text-xs">${r.message || "No special message provided"}</td>
          <td class="py-3.5">${renderStatusBadge(r.request_status)}</td>
        </tr>`
      )
      .join("");
  } catch (err) {
    tbody.innerHTML = `<tr><td colspan="5" class="py-4 text-center text-red-500 text-xs">Failed to load inquiries: ${err.message}</td></tr>`;
  }
}

// --- 4. RECENTLY VIEWED TAB ---
function loadRecentlyViewed() {
  const recentIds = getRecentIds();
  const grid = document.getElementById("recent-accommodations-grid");
  const recentItems = cachedAccommodations.filter((a) => recentIds.includes(a.accommodation_id));

  if (!recentItems.length) {
    grid.innerHTML = `
      <div class="col-span-3 bg-white border border-gray-100 rounded-2xl p-8 text-center space-y-2 shadow-sm">
        <p class="text-3xl">🕒</p>
        <p class="font-bold text-base text-gray-700">No recently viewed hostels</p>
        <p class="text-xs text-gray-500">Hostels you inspect or request viewings for will be recorded here.</p>
      </div>`;
    return;
  }

  grid.innerHTML = recentItems.map(renderAccommodationCard).join("");
  attachCardListeners(grid);
}

// --- TAB SWITCHING NAVIGATION ---
document.querySelectorAll(".student-nav").forEach((btn) => {
  btn.addEventListener("click", () => {
    const tab = btn.getAttribute("data-student-tab");
    document.querySelectorAll(".student-section").forEach((sec) => sec.classList.add("hidden"));
    document.getElementById(`tab-${tab}`)?.classList.remove("hidden");

    document.querySelectorAll(".student-nav").forEach((n) => {
      n.classList.remove("bg-[#F9EFF1]", "text-[#781228]", "font-semibold");
      n.classList.add("text-gray-600");
    });
    btn.classList.add("bg-[#F9EFF1]", "text-[#781228]", "font-semibold");
    btn.classList.remove("text-gray-600");

    if (btn.getAttribute("data-scroll-find") === "true") {
      document.getElementById("listings-section")?.scrollIntoView({ behavior: "smooth" });
    }

    if (tab === "overview") fetchListings();
    if (tab === "saved") loadSavedHostels();
    if (tab === "messages") loadStudentRequests();
    if (tab === "recently-viewed") loadRecentlyViewed();
  });
});

// --- Search Form Listener ---
document.getElementById("search-form")?.addEventListener("submit", (e) => {
  e.preventDefault();
  fetchListings();
});

// --- Modal Handlers ---
document.getElementById("close-modal")?.addEventListener("click", () => {
  document.getElementById("booking-modal").classList.add("hidden");
});

document.getElementById("booking-form")?.addEventListener("submit", async (e) => {
  e.preventDefault();
  const submitBtn = document.getElementById("booking-submit-btn");
  const preferredDate = document.getElementById("modal-date").value || null;

  submitBtn.disabled = true;
  submitBtn.textContent = "Submitting to Caretaker...";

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
    alert("Success! Your viewing/booking request has been submitted to the Caretaker. You can track its status in the 'Messages & Inquiries' tab.");
    loadStudentRequests();
  } catch (err) {
    alert("Error submitting request: " + err.message);
  } finally {
    submitBtn.disabled = false;
    submitBtn.textContent = "Submit Request";
  }
});

// Initial boot
updateBadges();
fetchListings();
loadStudentRequests(); // fetch count for badge
