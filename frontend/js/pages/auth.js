import { apiFetch } from "../core/api.js";
import { Store } from "../core/store.js";
import { redirectByRole } from "../core/router.js";

let pendingEmail = sessionStorage.getItem("sakakeja_pending_email") || "";

const loginForm = document.getElementById("login-form");
const signupForm = document.getElementById("signup-form");
const otpForm = document.getElementById("otp-form");
const errorBox = document.getElementById("auth-error");
const tabLogin = document.getElementById("tab-login");
const tabSignup = document.getElementById("tab-signup");
const otpBackBtn = document.getElementById("otp-back-btn");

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

otpBackBtn?.addEventListener("click", () => {
  errorBox.classList.add("hidden");
  otpForm.classList.add("hidden");
  signupForm.classList.remove("hidden");
});

// Step A: Register & trigger email verification code
signupForm?.addEventListener("submit", async (e) => {
  e.preventDefault();
  errorBox.classList.add("hidden");
  const email = document.getElementById("reg-email").value.trim();
  const submitBtn = signupForm.querySelector("button[type='submit']");
  const originalText = submitBtn.textContent;

  submitBtn.disabled = true;
  submitBtn.textContent = "Sending Confirmation Code...";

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
    sessionStorage.setItem("sakakeja_pending_email", email);
    document.getElementById("otp-target-email").textContent = email;
    signupForm.classList.add("hidden");
    otpForm.classList.remove("hidden");

    const otpInput = document.getElementById("otp-code");
    if (otpInput) {
      otpInput.value = "";
      otpInput.focus();
    }
  } catch (err) {
    showError(err.message);
  } finally {
    submitBtn.disabled = false;
    submitBtn.textContent = originalText;
  }
});

// Step B: Verify 6-digit email code
otpForm?.addEventListener("submit", async (e) => {
  e.preventDefault();
  errorBox.classList.add("hidden");

  const emailToVerify = pendingEmail || sessionStorage.getItem("sakakeja_pending_email") || "";
  const code = document.getElementById("otp-code").value.trim();
  const submitBtn = document.getElementById("otp-submit-btn");

  if (!emailToVerify) {
    showError("Session expired. Please fill out the registration form again.");
    setActiveTab(false);
    return;
  }

  submitBtn.disabled = true;
  submitBtn.textContent = "Verifying Code...";

  try {
    const session = await apiFetch("/auth/verify-otp", {
      method: "POST",
      body: JSON.stringify({
        email: emailToVerify,
        code: code,
      }),
    });
    sessionStorage.removeItem("sakakeja_pending_email");
    Store.setSession(session);
    redirectByRole(session.role);
  } catch (err) {
    showError(err.message);
  } finally {
    submitBtn.disabled = false;
    submitBtn.textContent = "Confirm Email & Continue";
  }
});

// Standard Login
loginForm?.addEventListener("submit", async (e) => {
  e.preventDefault();
  errorBox.classList.add("hidden");
  const submitBtn = loginForm.querySelector("button[type='submit']");
  const originalText = submitBtn.textContent;

  submitBtn.disabled = true;
  submitBtn.textContent = "Signing In...";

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
  } finally {
    submitBtn.disabled = false;
    submitBtn.textContent = originalText;
  }
});
