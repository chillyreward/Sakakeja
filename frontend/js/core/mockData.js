const STORAGE_KEY = "sakakeja_mock_db_v1";

const INITIAL_DB = {
  users: [
    { user_id: 101, full_name: "Amani Kamau", email: "amani@cuea.edu", phone_number: "0712345678", role: "student", account_status: "active" },
    { user_id: 102, full_name: "Bob Smith", email: "bob@sakakeja.co.ke", phone_number: "0723456789", role: "caretaker", account_status: "active" },
    { user_id: 103, full_name: "Charlie Davis", email: "charlie@strathmore.edu", phone_number: "0734567890", role: "student", account_status: "suspended" },
    { user_id: 104, full_name: "Diana Prince", email: "admin@sakakeja.co.ke", phone_number: "0745678901", role: "admin", account_status: "active" },
  ],
  institutions: [
    { institution_id: 1, institution_name: "Catholic University of Eastern Africa (CUEA)", location: "Lang'ata / Rongai", institution_type: "university" },
    { institution_id: 2, institution_name: "Strathmore University", location: "Madaraka, Nairobi", institution_type: "university" },
    { institution_id: 3, institution_name: "Kenyatta University", location: "Kahawa, Nairobi", institution_type: "university" },
    { institution_id: 4, institution_name: "University of Nairobi", location: "Nairobi CBD / Kikuyu", institution_type: "university" },
  ],
  amenities: [
    { amenity_id: 1, amenity_name: "High-Speed Wi-Fi" },
    { amenity_id: 2, amenity_name: "24/7 Security & CCTV" },
    { amenity_id: 3, amenity_name: "Borehole Water" },
    { amenity_id: 4, amenity_name: "Study Desk" },
    { amenity_id: 5, amenity_name: "Backup Generator" },
  ],
  accommodations: [
    {
      accommodation_id: 1,
      user_id: 102,
      institution_id: 1,
      accommodation_name: "Sunrise Hostels",
      description: "Spacious single rooms 5 mins walk from CUEA gate with fiber Wi-Fi and hot showers.",
      location: "Ongata Rongai",
      room_type: "single",
      monthly_rent: 15000,
      available_rooms: 5,
      approval_status: "pending",
      amenities: [{ amenity_id: 1, amenity_name: "High-Speed Wi-Fi" }, { amenity_id: 2, amenity_name: "24/7 Security & CCTV" }],
    },
    {
      accommodation_id: 2,
      user_id: 102,
      institution_id: 2,
      accommodation_name: "Elite Studios",
      description: "Modern self-contained studio apartments near Strathmore University with rooftop lounge.",
      location: "Madaraka, Nairobi",
      room_type: "studio",
      monthly_rent: 12000,
      available_rooms: 2,
      approval_status: "approved",
      amenities: [{ amenity_id: 1, amenity_name: "High-Speed Wi-Fi" }, { amenity_id: 3, amenity_name: "Borehole Water" }],
    },
    {
      accommodation_id: 3,
      user_id: 102,
      institution_id: 1,
      accommodation_name: "Greenview Apartments",
      description: "Quiet 1-bedroom student apartments with private balcony and 24/7 biometric security.",
      location: "Rongai",
      room_type: "one_bedroom",
      monthly_rent: 18000,
      available_rooms: 3,
      approval_status: "approved",
      amenities: [{ amenity_id: 2, amenity_name: "24/7 Security & CCTV" }, { amenity_id: 5, amenity_name: "Backup Generator" }],
    },
    {
      accommodation_id: 4,
      user_id: 102,
      institution_id: 4,
      accommodation_name: "Pioneer Villas",
      description: "Affordable shared & single student units with study desks and constant water supply.",
      location: "Kikuyu",
      room_type: "shared",
      monthly_rent: 8000,
      available_rooms: 10,
      approval_status: "approved",
      amenities: [{ amenity_id: 1, amenity_name: "High-Speed Wi-Fi" }, { amenity_id: 4, amenity_name: "Study Desk" }],
    },
  ],
  requests: [
    { request_id: 1, user_id: 101, full_name: "Amani Kamau", accommodation_id: 2, accommodation_name: "Elite Studios", request_type: "viewing", preferred_date: "2026-11-18", request_status: "approved" },
    { request_id: 2, user_id: 101, full_name: "Amani Kamau", accommodation_id: 4, accommodation_name: "Pioneer Villas", request_type: "booking", preferred_date: "2026-11-20", request_status: "pending" },
  ],
  reviews: [],
};

function getDB() {
  const raw = localStorage.getItem(STORAGE_KEY);
  if (!raw) {
    localStorage.setItem(STORAGE_KEY, JSON.stringify(INITIAL_DB));
    return structuredClone(INITIAL_DB);
  }
  return JSON.parse(raw);
}

function saveDB(db) {
  localStorage.setItem(STORAGE_KEY, JSON.stringify(db));
}

export function handleMockRequest(endpoint, options = {}) {
  const db = getDB();
  const method = (options.method || "GET").toUpperCase();
  const body = options.body ? JSON.parse(options.body) : {};
  const [path, queryStr] = endpoint.split("?");
  const params = new URLSearchParams(queryStr || "");

  // --- AUTH ---
  if (path === "/auth/signup" && method === "POST") {
    localStorage.setItem("sakakeja_pending_user", JSON.stringify(body));
    return { message: "Demo OTP sent! Use code 123456 to confirm." };
  }
  if (path === "/auth/verify-otp" && method === "POST") {
    const pending = JSON.parse(localStorage.getItem("sakakeja_pending_user") || "{}");
    const newUser = {
      user_id: db.users.length + 101,
      full_name: pending.full_name || "New User",
      email: body.email,
      phone_number: pending.phone_number || "0700000000",
      role: pending.role || "student",
      account_status: "active",
    };
    db.users.push(newUser);
    saveDB(db);
    return { access_token: "mock-jwt-token", role: newUser.role, full_name: newUser.full_name };
  }
  if (path === "/auth/login" && method === "POST") {
    const found = db.users.find((u) => u.email.toLowerCase() === body.email.toLowerCase());
    if (!found) throw new Error("Account not found. Try Create Account or Quick UI Preview.");
    if (found.account_status === "suspended") throw new Error("Account suspended by administrator.");
    return { access_token: "mock-jwt-token", role: found.role, full_name: found.full_name };
  }

  // --- STUDENT LISTINGS & REQUESTS ---
  if (path === "/accommodations" && method === "GET") {
    let list = db.accommodations.filter((a) => a.approval_status === "approved");
    const q = (params.get("q") || "").toLowerCase();
    const roomType = params.get("room_type");
    const maxRent = Number(params.get("max_rent") || 0);

    if (q) list = list.filter((a) => a.accommodation_name.toLowerCase().includes(q) || a.location.toLowerCase().includes(q));
    if (roomType) list = list.filter((a) => a.room_type === roomType);
    if (maxRent > 0) list = list.filter((a) => a.monthly_rent <= maxRent);
    return list;
  }

  if (path === "/requests" && method === "POST") {
    const acc = db.accommodations.find((a) => a.accommodation_id === body.accommodation_id);
    const newReq = {
      request_id: db.requests.length + 1,
      user_id: 101,
      full_name: localStorage.getItem("sakakeja_name") || "Amani Kamau",
      accommodation_id: body.accommodation_id,
      accommodation_name: acc ? acc.accommodation_name : "Hostel",
      request_type: body.request_type,
      preferred_date: body.preferred_date,
      request_status: "pending",
    };
    db.requests.unshift(newReq);
    saveDB(db);
    return newReq;
  }

  // --- CARETAKER PORTAL ---
  if (path === "/caretaker/accommodations" && method === "GET") {
    return db.accommodations;
  }
  if (path === "/accommodations" && method === "POST") {
    const selectedAmenities = db.amenities.filter((am) => (body.amenity_ids || []).includes(am.amenity_id));
    const newAcc = {
      accommodation_id: db.accommodations.length + 1,
      user_id: 102,
      institution_id: body.institution_id,
      accommodation_name: body.accommodation_name,
      description: body.description,
      location: body.location,
      room_type: body.room_type,
      monthly_rent: body.monthly_rent,
      available_rooms: body.available_rooms,
      approval_status: "pending",
      amenities: selectedAmenities,
    };
    db.accommodations.unshift(newAcc);
    saveDB(db);
    return newAcc;
  }
  if (path.startsWith("/accommodations/") && method === "PATCH") {
    const id = Number(path.split("/")[2]);
    const acc = db.accommodations.find((a) => a.accommodation_id === id);
    if (acc) Object.assign(acc, body);
    saveDB(db);
    return acc;
  }
  if (path === "/caretaker/requests" && method === "GET") {
    return db.requests.map((r) => ({ ...r, student_name: r.full_name }));
  }
  if (path.startsWith("/requests/") && path.endsWith("/status") && method === "PATCH") {
    const id = Number(path.split("/")[2]);
    const req = db.requests.find((r) => r.request_id === id);
    if (req) req.request_status = body.request_status;
    saveDB(db);
    return req;
  }

  // --- INSTITUTIONS & AMENITIES ---
  if (path === "/institutions" && method === "GET") return db.institutions;
  if (path === "/institutions" && method === "POST") {
    const inst = { institution_id: db.institutions.length + 1, ...body };
    db.institutions.push(inst);
    saveDB(db);
    return inst;
  }
  if (path === "/amenities" && method === "GET") return db.amenities;

  // --- ADMIN PANEL ---
  if (path === "/admin/dashboard" && method === "GET") {
    return {
      total_users: db.users.length,
      pending_accommodations: db.accommodations.filter((a) => a.approval_status === "pending").length,
      active_listings: db.accommodations.filter((a) => a.approval_status === "approved").length,
      total_institutions: db.institutions.length,
      recent_activity: db.requests,
    };
  }
  if (path === "/admin/users" && method === "GET") {
    const role = params.get("role");
    return role && role !== "all" ? db.users.filter((u) => u.role === role) : db.users;
  }
  if (path.startsWith("/admin/users/") && path.endsWith("/status") && method === "PATCH") {
    const id = Number(path.split("/")[3]);
    const user = db.users.find((u) => u.user_id === id);
    if (user) user.account_status = user.account_status === "active" ? "suspended" : "active";
    saveDB(db);
    return user;
  }
  if (path === "/admin/accommodations" && method === "GET") {
    const status = params.get("status");
    return status && status !== "all" ? db.accommodations.filter((a) => a.approval_status === status) : db.accommodations;
  }
  if (path.startsWith("/admin/accommodations/") && path.endsWith("/review") && method === "POST") {
    const id = Number(path.split("/")[3]);
    const acc = db.accommodations.find((a) => a.accommodation_id === id);
    if (acc) acc.approval_status = body.decision;
    db.reviews.push({ review_id: db.reviews.length + 1, accommodation_id: id, ...body });
    saveDB(db);
    return acc;
  }

  return [];
}