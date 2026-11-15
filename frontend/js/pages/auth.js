import { apiFetch } from "../core/api.js";
import { Store } from "../core/store.js";
import { redirectByRole } from "../core/router.js";

let pendingEmail = "";

const loginForm = document.getElementById("login-form");
const signupForm = document.getElementById("signup-form");
const otpForm = document.getElementById("otp-form");
const errorBox = document.getElementById("auth-error");
const tabLogin = document.getElementById("tab-login");
const tabSignup = document.getElementById("tab-signup");

function showError(msg) {
  errorBox.textContent = msg;
  errorBox.classList.remove("hidden");
}

function setActiveTab(isLogin) {
  errorBox.classList.add("hidden");
  otpForm.classList.add("hidden");
  if (isLogin) {
    loginForm.classList.remove("hidden");
    signupForm.classList.add("hidden");
    tabLogin.classList.add("border-b-2", "border-[#781228]", "text-[#781228]");
    tabSignup.classList.remove("border-b-2", "border-[#781228]", "text-[#781228]");
  } else {
    signupForm.classList.remove("hidden");
    loginForm.classList.add("hidden");
    tabSignup.classList.add("border-b-2", "border-[#781228]", "text-[#781228]");
    tabLogin.classList.remove("border-b-2", "border-[#781228]", "text-[#781228]");
  }
}

tabLogin?.addEventListener("click", () => setActiveTab(true));
tabSignup?.addEventListener("click", () => setActiveTab(false));

// Step A: Register & trigger email verification code
signupForm?.addEventListener("submit", async (e) => {
  e.preventDefault();
  errorBox.classList.add("hidden");
  const email = document.getElementById("reg-email").value.trim();

  try {
    await apiFetch("/auth/signup", {
      method: "POST",
      body: JSON.stringify({
        full_name: document.getElementById("reg-name").value.trim(),
        email,
        phone_number: document.getElementById("reg-phone").value.trim(),
        role: document.getElementById("reg-role").value, // 'student' | 'caretaker'
        password: document.getElementById("reg-password").value,
      }),
    });

    pendingEmail = email;
    document.getElementById("otp-target-email").textContent = email;
    signupForm.classList.add("hidden");
    otpForm.classList.remove("hidden");
  } catch (err) {
    showError(err.message);
  }
});

// Step B: Verify 6-digit email code
otpForm?.addEventListener("submit", async (e) => {
  e.preventDefault();
  errorBox.classList.add("hidden");

  try {
    const session = await apiFetch("/auth/verify-otp", {
      method: "POST",
      body: JSON.stringify({
        email: pendingEmail,
        code: document.getElementById("otp-code").value.trim(),
      }),
    });
    Store.setSession(session);
    redirectByRole(session.role);
  } catch (err) {
    showError(err.message);
  }
});

// Standard Login
loginForm?.addEventListener("submit", async (e) => {
  e.preventDefault();
  errorBox.classList.add("hidden");

  try {
    const session = await apiFetch("/auth/login", {
      method: "POST",
      body: JSON.stringify({
        email: document.getElementById("login-email").value.trim(),
        password: document.getElementById("login-password").value,
      }),
    });
    Store.setSession(session);
    redirectByRole(session.role);
  } catch (err) {
    showError(err.message);
  }
});