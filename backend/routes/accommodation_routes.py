"""
Accommodation Routes
Implements:
- Student property search and filtering
- Caretaker listing publication and room vacancy updates
"""
from fastapi import APIRouter, HTTPException, Depends, Query, status
from pydantic import BaseModel, Field
from typing import Optional, List
from backend.dao.accommodation_dao import AccommodationDAO
from backend.dependencies import get_current_user_optional, get_current_user

router = APIRouter(tags=["Accommodations"])


class CreateAccommodationRequest(BaseModel):
    institution_id: int
    accommodation_name: str = Field(..., min_length=2, max_length=150)
    location: str = Field(..., min_length=2, max_length=150)
    room_type: str = Field(..., pattern="^(single|shared|studio|one_bedroom|other)$")
    monthly_rent: float = Field(..., gt=0)
    available_rooms: int = Field(..., ge=0)
    description: Optional[str] = None
    amenity_ids: Optional[List[int]] = []


class UpdateAccommodationRequest(BaseModel):
    monthly_rent: Optional[float] = Field(None, gt=0)
    available_rooms: Optional[int] = Field(None, ge=0)


@router.get("/accommodations")
def get_accommodations(
    q: Optional[str] = Query(None),
    room_type: Optional[str] = Query(None),
    max_rent: Optional[float] = Query(None),
):
    """Retrieves approved student accommodations matching search criteria."""
    try:
        return AccommodationDAO.list_approved(q=q, room_type=room_type, max_rent=max_rent)
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@router.get("/accommodations/{accommodation_id}")
def get_accommodation_by_id(accommodation_id: int):
    """Retrieves detailed information for a single accommodation."""
    acc = AccommodationDAO.get_by_id(accommodation_id)
    if not acc:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Accommodation listing not found.")
    return acc.to_dict()


@router.get("/caretaker/accommodations")
def get_caretaker_accommodations(user: Optional[dict] = Depends(get_current_user_optional)):
    """Retrieves properties managed by the authenticated caretaker."""
    # If authenticated, filter by caretaker's ID; otherwise return sample caretaker's (ID 4 or 2)
    user_id = user["sub"] if user else 4
    return AccommodationDAO.list_by_caretaker(user_id)


@router.post("/accommodations", status_code=status.HTTP_201_CREATED)
def create_accommodation(
    payload: CreateAccommodationRequest,
    user: Optional[dict] = Depends(get_current_user_optional),
):
    """
    Submits a new accommodation for admin vetting.
    Associates the listing with selected amenities.
    """
    try:
        user_id = user["sub"] if user else 4  # Default to Caretaker Bob Smith if demo mode
        acc_id = AccommodationDAO.create(
            user_id=user_id,
            institution_id=payload.institution_id,
            accommodation_name=payload.accommodation_name,
            location=payload.location,
            room_type=payload.room_type,
            monthly_rent=payload.monthly_rent,
            available_rooms=payload.available_rooms,
            description=payload.description,
            amenity_ids=payload.amenity_ids,
        )
        return {
            "message": "Accommodation listing submitted for administrator vetting.",
            "accommodation_id": acc_id,
        }
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@router.patch("/accommodations/{accommodation_id}")
def update_accommodation(accommodation_id: int, payload: UpdateAccommodationRequest):
    """Updates property monthly rent and available vacancies."""
    try:
        updated = AccommodationDAO.update(
            accommodation_id=accommodation_id,
            monthly_rent=payload.monthly_rent,
            available_rooms=payload.available_rooms,
        )
        if not updated:
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="No fields provided to update.")
        return {"message": "Property details successfully updated."}
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
