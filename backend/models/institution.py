"""
Institution and Amenity Models
Encapsulate academic institutions directory and hostel amenity tags.
"""
from typing import Optional, Dict, Any


class Institution:
    """Represents a higher education university or college."""

    INSTITUTION_TYPES = ("university", "college")

    def __init__(
        self,
        institution_id: Optional[int],
        institution_name: str,
        location: str,
        institution_type: str = "university",
    ):
        self._institution_id = institution_id
        self._institution_name = institution_name
        self._location = location
        self._institution_type = institution_type if institution_type in self.INSTITUTION_TYPES else "university"

    @property
    def institution_id(self) -> Optional[int]:
        return self._institution_id

    @property
    def institution_name(self) -> str:
        return self._institution_name

    @property
    def location(self) -> str:
        return self._location

    @property
    def institution_type(self) -> str:
        return self._institution_type

    def to_dict(self) -> Dict[str, Any]:
        return {
            "institution_id": self._institution_id,
            "institution_name": self._institution_name,
            "location": self._location,
            "institution_type": self._institution_type,
        }


class Amenity:
    """Represents an amenity/facility offered by accommodations (e.g. Wi-Fi, Water)."""

    def __init__(
        self,
        amenity_id: Optional[int],
        amenity_name: str,
        description: Optional[str] = None,
    ):
        self._amenity_id = amenity_id
        self._amenity_name = amenity_name
        self._description = description

    @property
    def amenity_id(self) -> Optional[int]:
        return self._amenity_id

    @property
    def amenity_name(self) -> str:
        return self._amenity_name

    @property
    def description(self) -> Optional[str]:
        return self._description

    def to_dict(self) -> Dict[str, Any]:
        return {
            "amenity_id": self._amenity_id,
            "amenity_name": self._amenity_name,
            "description": self._description,
        }
