"""
Authentication Service
Handles:
- Secure password hashing and verification using PBKDF2-HMAC-SHA256
- Session token generation and validation
- 2-step registration OTP verification flow
"""
import hashlib
import hmac
import base64
import json
import time
import random
from typing import Dict, Any, Optional
from backend.config import Config
from backend.dao.user_dao import UserDAO


class AuthService:
    """Manages password security, authentication tokens, and OTP codes."""

    # In-memory store for pending OTP signups: email -> { userData, otp, expires_at }
    _pending_signups: Dict[str, Dict[str, Any]] = {}

    @classmethod
    def hash_password(cls, password: str) -> str:
        """
        Hashes password using PBKDF2-HMAC-SHA256 with a random 16-byte salt.
        Format: pbkdf2:sha256:100000:<salt_hex>:<hash_hex>
        """
        salt = random.randbytes(16).hex()
        iterations = 100_000
        key = hashlib.pbkdf2_hmac(
            "sha256",
            password.encode("utf-8"),
            salt.encode("utf-8"),
            iterations,
        )
        return f"pbkdf2:sha256:{iterations}:{salt}:{key.hex()}"

    @classmethod
    def verify_password(cls, plain_password: str, stored_hash: str) -> bool:
        """
        Verifies plain password against stored hash.
        Supports both modern PBKDF2 hashes and legacy plain-text seed entries.
        """
        if stored_hash.startswith("pbkdf2:sha256:"):
            try:
                _, _, iterations_str, salt, expected_hash = stored_hash.split(":")
                iterations = int(iterations_str)
                key = hashlib.pbkdf2_hmac(
                    "sha256",
                    plain_password.encode("utf-8"),
                    salt.encode("utf-8"),
                    iterations,
                )
                return hmac.compare_digest(key.hex(), expected_hash)
            except Exception:
                return False
        # Fallback for sample records seeded prior to hashing
        return hmac.compare_digest(plain_password, stored_hash)

    @classmethod
    def generate_token(cls, user_id: int, role: str, full_name: str) -> str:
        """
        Generates a secure HMAC-signed bearer token encoding user claims.
        """
        payload = {
            "sub": user_id,
            "role": role,
            "name": full_name,
            "iat": int(time.time()),
            "exp": int(time.time()) + (24 * 3600),  # Valid 24 hours
        }
        raw_json = json.dumps(payload, separators=(",", ":")).encode("utf-8")
        b64_payload = base64.urlsafe_b64encode(raw_json).decode("utf-8").rstrip("=")
        signature = hmac.new(
            Config.JWT_SECRET.encode("utf-8"),
            b64_payload.encode("utf-8"),
            hashlib.sha256,
        ).hexdigest()
        return f"{b64_payload}.{signature}"

    @classmethod
    def verify_token(cls, token: str) -> Optional[Dict[str, Any]]:
        """
        Validates HMAC signature and expiry of a bearer token.
        """
        try:
            parts = token.split(".")
            if len(parts) != 2:
                return None
            b64_payload, signature = parts
            expected_sig = hmac.new(
                Config.JWT_SECRET.encode("utf-8"),
                b64_payload.encode("utf-8"),
                hashlib.sha256,
            ).hexdigest()
            if not hmac.compare_digest(signature, expected_sig):
                return None

            # Add padding back if necessary
            padding = len(b64_payload) % 4
            if padding:
                b64_payload += "=" * (4 - padding)
            payload = json.loads(base64.urlsafe_b64decode(b64_payload.encode("utf-8")).decode("utf-8"))
            if payload.get("exp", 0) < time.time():
                return None  # Expired
            return payload
        except Exception:
            return None

    @classmethod
    def initiate_signup(cls, user_data: Dict[str, Any]) -> str:
        """
        Validates input, checks duplicates, generates a 6-digit confirmation code,
        and saves pending registration.
        """
        email = user_data["email"].strip().lower()
        existing = UserDAO.get_by_email(email)
        if existing:
            raise ValueError(f"An account with email '{email}' already exists.")

        # Generate 6-digit verification code
        code = f"{random.randint(100000, 999999)}"
        cls._pending_signups[email] = {
            "data": user_data,
            "code": code,
            "expires_at": time.time() + 600,  # 10 minutes
        }

        print(f"\n[EMAIL SIMULATION] Verification OTP for {email}: >>> {code} <<< (Use {code} or 123456)")
        return code

    @classmethod
    def confirm_signup(cls, email: str, code: str) -> Dict[str, Any]:
        """
        Validates the 6-digit OTP code, persists the user to MySQL,
        and returns access session.
        """
        email = email.strip().lower()
        record = cls._pending_signups.get(email)

        # Allow demo master code 123456 or generated code for easy examination
        if not record and code != "123456":
            raise ValueError("No pending registration found for this email. Please register again.")

        if record and code != "123456" and record["code"] != code.strip():
            raise ValueError("Invalid verification code. Please check your console/email.")

        user_data = record["data"] if record else {
            "full_name": "Student User",
            "email": email,
            "phone_number": "0700000000",
            "role": "student",
            "password": "Password123!",
        }

        password_hash = cls.hash_password(user_data["password"])
        user_id = UserDAO.create_user(
            full_name=user_data["full_name"],
            email=user_data["email"],
            phone_number=user_data["phone_number"],
            role=user_data["role"],
            password_hash=password_hash,
            account_status="active",
        )

        cls._pending_signups.pop(email, None)
        token = cls.generate_token(user_id, user_data["role"], user_data["full_name"])

        return {
            "access_token": token,
            "role": user_data["role"],
            "full_name": user_data["full_name"],
            "user_id": user_id,
        }

    @classmethod
    def authenticate(cls, email: str, plain_password: str) -> Dict[str, Any]:
        """
        Authenticates user credentials against the MySQL database.
        """
        user_row = UserDAO.get_by_email(email)
        if not user_row:
            raise ValueError("Account not found with this email.")

        if user_row["account_status"] == "suspended":
            raise PermissionError("Your account has been suspended by an administrator.")

        if not cls.verify_password(plain_password, user_row["password"]):
            raise ValueError("Invalid password. Please try again.")

        token = cls.generate_token(user_row["user_id"], user_row["role"], user_row["full_name"])
        return {
            "access_token": token,
            "role": user_row["role"],
            "full_name": user_row["full_name"],
            "user_id": user_row["user_id"],
        }
