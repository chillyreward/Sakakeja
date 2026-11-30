"""
User Base Class
Demonstrates:
- Encapsulation: Private instance attributes with public property getters/setters
- Abstraction & Polymorphism: Abstract/base method get_dashboard_summary() implemented by subclasses
"""
from abc import ABC, abstractmethod
from typing import Optional, Dict, Any


class User(ABC):
    """
    Abstract base class representing a registered user in SakaKeja.
    Demonstrates OOP Encapsulation and Polymorphism.
    """

    def __init__(
        self,
        user_id: Optional[int],
        full_name: str,
        email: str,
        phone_number: str,
        role: str,
        account_status: str = "active",
        created_at: Optional[str] = None,
    ):
        self._user_id = user_id
        self._full_name = full_name
        self._email = email
        self._phone_number = phone_number
        self._role = role
        self._account_status = account_status
        self._created_at = created_at

    # --- Property Getters (Encapsulation) ---

    @property
    def user_id(self) -> Optional[int]:
        return self._user_id

    @property
    def full_name(self) -> str:
        return self._full_name

    @full_name.setter
    def full_name(self, value: str) -> None:
        if not value or len(value.strip()) == 0:
            raise ValueError("Full name cannot be empty.")
        self._full_name = value.strip()

    @property
    def email(self) -> str:
        return self._email

    @email.setter
    def email(self, value: str) -> None:
        if not value or "@" not in value:
            raise ValueError("Invalid email format.")
        self._email = value.strip().lower()

    @property
    def phone_number(self) -> str:
        return self._phone_number

    @phone_number.setter
    def phone_number(self, value: str) -> None:
        if not value:
            raise ValueError("Phone number cannot be empty.")
        self._phone_number = value.strip()

    @property
    def role(self) -> str:
        return self._role

    @property
    def account_status(self) -> str:
        return self._account_status

    @account_status.setter
    def account_status(self, value: str) -> None:
        if value not in ("active", "suspended"):
            raise ValueError("Invalid account status. Must be 'active' or 'suspended'.")
        self._account_status = value

    @property
    def created_at(self) -> Optional[str]:
        return str(self._created_at) if self._created_at else None

    # --- Methods ---

    def is_active(self) -> bool:
        """Returns True if user account is active."""
        return self._account_status == "active"

    @abstractmethod
    def get_dashboard_summary(self) -> Dict[str, Any]:
        """
        Polymorphic method overridden by subclasses (Student, Caretaker, Admin)
        to return role-specific dashboard information.
        """
        pass

    def to_dict(self) -> Dict[str, Any]:
        """Converts user instance attributes to a dictionary (for JSON serialization)."""
        return {
            "user_id": self._user_id,
            "full_name": self._full_name,
            "email": self._email,
            "phone_number": self._phone_number,
            "role": self._role,
            "account_status": self._account_status,
            "created_at": self.created_at,
        }

    def __repr__(self) -> str:
        return f"<{self.__class__.__name__} ID={self._user_id} Name='{self._full_name}' Role='{self._role}'>"
