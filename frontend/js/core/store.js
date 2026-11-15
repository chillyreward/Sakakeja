const KEYS = {
  TOKEN: "sakakeja_token",
  ROLE: "sakakeja_role",
  NAME: "sakakeja_name",
};

export const Store = {
  setSession({ access_token, role, full_name }) {
    localStorage.setItem(KEYS.TOKEN, access_token);
    localStorage.setItem(KEYS.ROLE, role);
    localStorage.setItem(KEYS.NAME, full_name);
  },
  getToken: () => localStorage.getItem(KEYS.TOKEN),
  getRole: () => localStorage.getItem(KEYS.ROLE),
  getName: () => localStorage.getItem(KEYS.NAME) || "User",
  clear() {
    Object.values(KEYS).forEach((key) => localStorage.removeItem(key));
  },
};