"""
User DAO (Data Access Object)
Encapsulates SQL operations for the 'users' table using parameterized queries.
Instantiates and returns OOP User domain objects.
"""
from typing import Optional, List, Dict, Any
from backend.db.connection import DatabaseConnection
from backend.models.user import User
from backend.models.student import Student
from backend.models.caretaker import Caretaker
from backend.models.admin import Admin


class UserDAO:
    """Handles persistence operations for users."""

    @staticmethod
    def _map_row_to_user(row: Dict[str, Any]) -> User:
        """Helper method mapping a database dictionary row to the appropriate OOP User subclass."""
        role = row["role"]
        kwargs = {
            "user_id": row["user_id"],
            "full_name": row["full_name"],
            "email": row["email"],
            "phone_number": row["phone_number"],
            "account_status": row["account_status"],
            "created_at": row["created_at"],
        }
        if role == "student":
            return Student(**kwargs)
        elif role == "caretaker":
            return Caretaker(**kwargs)
        elif role == "admin":
            return Admin(**kwargs)
        else:
            return Student(**kwargs)

    @classmethod
    def get_by_id(cls, user_id: int) -> Optional[User]:
        sql = "SELECT * FROM users WHERE user_id = %s"
        row = DatabaseConnection.execute_query_one(sql, (user_id,))
        return cls._map_row_to_user(row) if row else None

    @classmethod
    def get_by_email(cls, email: str) -> Optional[Dict[str, Any]]:
        """Returns row dict including password hash for authentication verification."""
        sql = "SELECT * FROM users WHERE LOWER(email) = LOWER(%s)"
        return DatabaseConnection.execute_query_one(sql, (email.strip(),))

    @classmethod
    def create_user(
        cls,
        full_name: str,
        email: str,
        phone_number: str,
        role: str,
        password_hash: str,
        account_status: str = "active",
    ) -> int:
        """Inserts a new user record into MySQL using parameterized SQL."""
        sql = """
            INSERT INTO users (full_name, email, phone_number, role, password, account_status)
            VALUES (%s, %s, %s, %s, %s, %s)
        """
        params = (
            full_name.strip(),
            email.strip().lower(),
            phone_number.strip(),
            role.strip().lower(),
            password_hash,
            account_status,
        )
        return DatabaseConnection.execute_non_query(sql, params)

    @classmethod
    def list_users(cls, role: Optional[str] = None) -> List[Dict[str, Any]]:
        """Lists users with optional role filtering (used by Admin portal)."""
        if role and role != "all":
            sql = "SELECT user_id, full_name, email, phone_number, role, account_status, created_at FROM users WHERE role = %s ORDER BY user_id ASC"
            return DatabaseConnection.execute_query(sql, (role,))
        else:
            sql = "SELECT user_id, full_name, email, phone_number, role, account_status, created_at FROM users ORDER BY user_id ASC"
            return DatabaseConnection.execute_query(sql)

    @classmethod
    def toggle_status(cls, user_id: int) -> Optional[Dict[str, Any]]:
        """Toggles a user's account_status between 'active' and 'suspended'."""
        user = cls.get_by_id(user_id)
        if not user:
            return None
        new_status = "suspended" if user.account_status == "active" else "active"
        sql = "UPDATE users SET account_status = %s WHERE user_id = %s"
        DatabaseConnection.execute_non_query(sql, (new_status, user_id))
        return {
            "user_id": user_id,
            "full_name": user.full_name,
            "account_status": new_status,
        }
