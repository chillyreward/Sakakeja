import { Store } from "../core/store.js";

export function initNavbar() {
  const fullName = Store.getName();
  const role = Store.getRole();

  const nameEl = document.getElementById("header-user-name");
  const roleEl = document.getElementById("header-user-role");
  const initialsEl = document.getElementById("user-initials");
  const greetingEl = document.getElementById("greeting-name");

  if (nameEl) nameEl.textContent = fullName;
  if (roleEl && role) roleEl.textContent = role;
  if (greetingEl) greetingEl.textContent = fullName.split(" ")[0];

  if (initialsEl) {
    initialsEl.textContent = fullName
      .split(" ")
      .map((part) => part[0])
      .join("")
      .toUpperCase()
      .slice(0, 2);
  }

  document.getElementById("logout-btn")?.addEventListener("click", () => {
    Store.clear();
    window.location.href = "./index.html";
  });
}