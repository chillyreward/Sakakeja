"""
Student Model (Inherits from User)
Demonstrates OOP Inheritance and Polymorphic method override.
"""
from typing import Dict, Any, Optional
from .user import User


class Student(User):
    """
    Represents a student searching for accommodation.
    Inherits foundational attributes and methods from User.
    """

    def __init__(
        self,
        user_id: Optional[int],
        full_name: str,
        email: str,
        phone_number: str,
        account_status: str = "active",
        created_at: Optional[str] = None,
    ):
        super().__init__(
            user_id=user_id,
            full_name=full_name,
            email=email,
            phone_number=phone_number,
            role="student",
            account_status=account_status,
            created_at=created_at,
        )

    def get_dashboard_summary(self) -> Dict[str, Any]:
        """
        Polymorphic implementation of get_dashboard_summary for Students.
        """
        return {
            "role": "student",
            "full_name": self.full_name,
            "welcome_message": f"Welcome back {self.full_name}, explore student hostels near your campus.",
        }
