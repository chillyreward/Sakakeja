import { Store } from "./store.js";

const ROLE_PORTALS = {
  student: "./student.html",
  caretaker: "./caretaker.html",
  admin: "./admin.html",
};

export function redirectByRole(role) {
  window.location.href = ROLE_PORTALS[role] || "./index.html";
}

export function guardRoute(requiredRole) {
  const token = Store.getToken();
  const role = Store.getRole();

  if (!token || role !== requiredRole) {
    Store.clear();
    window.location.replace("./index.html");
  }
}