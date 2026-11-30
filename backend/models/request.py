"""
AccommodationRequest Model
Demonstrates Encapsulation and State Management (pending, approved, rejected, cancelled).
"""
from typing import Optional, Dict, Any


class AccommodationRequest:
    """
    Represents a student viewing or booking request for a property.
    """

    REQUEST_TYPES = ("booking", "viewing")
    STATUSES = ("pending", "approved", "rejected", "cancelled")

    def __init__(
        self,
        request_id: Optional[int],
        user_id: int,
        accommodation_id: int,
        request_type: str,
        preferred_date: Optional[str] = None,
        preferred_time: Optional[str] = None,
        message: Optional[str] = None,
        request_status: str = "pending",
        created_at: Optional[str] = None,
        student_name: Optional[str] = None,
        accommodation_name: Optional[str] = None,
    ):
        self._request_id = request_id
        self._user_id = user_id
        self._accommodation_id = accommodation_id
        self._request_type = request_type if request_type in self.REQUEST_TYPES else "viewing"
        self._preferred_date = preferred_date
        self._preferred_time = preferred_time
        self._message = message
        self._request_status = request_status if request_status in self.STATUSES else "pending"
        self._created_at = created_at
        self._student_name = student_name
        self._accommodation_name = accommodation_name

    @property
    def request_id(self) -> Optional[int]:
        return self._request_id

    @property
    def user_id(self) -> int:
        return self._user_id

    @property
    def accommodation_id(self) -> int:
        return self._accommodation_id

    @property
    def request_type(self) -> str:
        return self._request_type

    @property
    def preferred_date(self) -> Optional[str]:
        return str(self._preferred_date) if self._preferred_date else None

    @property
    def preferred_time(self) -> Optional[str]:
        return str(self._preferred_time) if self._preferred_time else None

    @property
    def message(self) -> Optional[str]:
        return self._message

    @property
    def request_status(self) -> str:
        return self._request_status

    @request_status.setter
    def request_status(self, new_status: str) -> None:
        if new_status not in self.STATUSES:
            raise ValueError(f"Invalid status '{new_status}'. Allowed: {self.STATUSES}")
        self._request_status = new_status

    def approve(self) -> None:
        self.request_status = "approved"

    def reject(self) -> None:
        self.request_status = "rejected"

    def cancel(self) -> None:
        self.request_status = "cancelled"

    def to_dict(self) -> Dict[str, Any]:
        """Converts instance attributes to dictionary matching frontend student and caretaker tables."""
        return {
            "request_id": self._request_id,
            "user_id": self._user_id,
            "student_name": self._student_name,
            "full_name": self._student_name,
            "accommodation_id": self._accommodation_id,
            "accommodation_name": self._accommodation_name,
            "request_type": self._request_type,
            "preferred_date": self.preferred_date,
            "preferred_time": self.preferred_time,
            "message": self._message,
            "request_status": self._request_status,
            "created_at": str(self._created_at) if self._created_at else None,
        }
