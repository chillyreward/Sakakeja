"""
Accommodation Model
Demonstrates:
- Encapsulation: Attribute protection and validation checks in setters
- Domain logic: room availability decrement/increment
"""
from typing import Optional, List, Dict, Any


class Accommodation:
    """
    Represents a student accommodation property listing.
    """

    ROOM_TYPES = ("single", "shared", "studio", "one_bedroom", "other")
    APPROVAL_STATUSES = ("pending", "approved", "rejected")

    def __init__(
        self,
        accommodation_id: Optional[int],
        user_id: int,
        institution_id: int,
        accommodation_name: str,
        location: str,
        room_type: str,
        monthly_rent: float,
        available_rooms: int = 0,
        description: Optional[str] = None,
        approval_status: str = "pending",
        created_at: Optional[str] = None,
        amenities: Optional[List[Dict[str, Any]]] = None,
    ):
        self._accommodation_id = accommodation_id
        self._user_id = user_id
        self._institution_id = institution_id
        self._accommodation_name = accommodation_name
        self._location = location
        self._room_type = room_type if room_type in self.ROOM_TYPES else "single"
        self._description = description
        self._approval_status = approval_status if approval_status in self.APPROVAL_STATUSES else "pending"
        self._created_at = created_at
        self._amenities = amenities or []

        # Validate through setters
        self.monthly_rent = monthly_rent
        self.available_rooms = available_rooms

    @property
    def accommodation_id(self) -> Optional[int]:
        return self._accommodation_id

    @property
    def user_id(self) -> int:
        return self._user_id

    @property
    def institution_id(self) -> int:
        return self._institution_id

    @property
    def accommodation_name(self) -> str:
        return self._accommodation_name

    @accommodation_name.setter
    def accommodation_name(self, value: str) -> None:
        if not value or not value.strip():
            raise ValueError("Accommodation name cannot be empty.")
        self._accommodation_name = value.strip()

    @property
    def location(self) -> str:
        return self._location

    @location.setter
    def location(self, value: str) -> None:
        if not value or not value.strip():
            raise ValueError("Location cannot be empty.")
        self._location = value.strip()

    @property
    def room_type(self) -> str:
        return self._room_type

    @room_type.setter
    def room_type(self, value: str) -> None:
        if value not in self.ROOM_TYPES:
            raise ValueError(f"Invalid room type '{value}'. Allowed: {self.ROOM_TYPES}")
        self._room_type = value

    @property
    def monthly_rent(self) -> float:
        return self._monthly_rent

    @monthly_rent.setter
    def monthly_rent(self, value: float) -> None:
        val = float(value)
        if val <= 0:
            raise ValueError("Monthly rent must be strictly greater than 0.")
        self._monthly_rent = val

    @property
    def available_rooms(self) -> int:
        return self._available_rooms

    @available_rooms.setter
    def available_rooms(self, value: int) -> None:
        val = int(value)
        if val < 0:
            raise ValueError("Available rooms cannot be negative.")
        self._available_rooms = val

    @property
    def approval_status(self) -> str:
        return self._approval_status

    @approval_status.setter
    def approval_status(self, value: str) -> None:
        if value not in self.APPROVAL_STATUSES:
            raise ValueError(f"Invalid status '{value}'. Allowed: {self.APPROVAL_STATUSES}")
        self._approval_status = value

    @property
    def description(self) -> Optional[str]:
        return self._description

    @property
    def created_at(self) -> Optional[str]:
        return str(self._created_at) if self._created_at else None

    @property
    def amenities(self) -> List[Dict[str, Any]]:
        return self._amenities

    def is_available(self) -> bool:
        """Checks if property has vacancies and is approved by admin."""
        return self._approval_status == "approved" and self._available_rooms > 0

    def decrement_room(self) -> None:
        """Decrements available rooms when a student booking is confirmed."""
        if self._available_rooms > 0:
            self._available_rooms -= 1
        else:
            raise ValueError("No rooms currently available to decrement.")

    def increment_room(self) -> None:
        """Increments available rooms if a booking is cancelled."""
        self._available_rooms += 1

    def to_dict(self) -> Dict[str, Any]:
        """Converts instance attributes to dictionary for JSON output matching frontend expectations."""
        return {
            "accommodation_id": self._accommodation_id,
            "user_id": self._user_id,
            "institution_id": self._institution_id,
            "accommodation_name": self._accommodation_name,
            "location": self._location,
            "room_type": self._room_type,
            "monthly_rent": self._monthly_rent,
            "available_rooms": self._available_rooms,
            "approval_status": self._approval_status,
            "description": self._description,
            "created_at": self.created_at,
            "amenities": self._amenities,
        }
