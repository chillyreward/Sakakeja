"""
Institution and Amenity Routes
Provides master catalogs for campuses and facilities.
"""
from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, Field
from typing import Optional
from backend.dao.institution_dao import InstitutionDAO

router = APIRouter(tags=["Institutions & Amenities"])


class CreateInstitutionRequest(BaseModel):
    institution_name: str = Field(..., min_length=2, max_length=150)
    location: str = Field(..., min_length=2, max_length=150)
    institution_type: str = Field("university", pattern="^(university|college)$")


@router.get("/institutions")
def list_institutions():
    """Retrieves list of registered higher education institutions."""
    return InstitutionDAO.list_institutions()


@router.post("/institutions", status_code=status.HTTP_201_CREATED)
def add_institution(payload: CreateInstitutionRequest):
    """Registers a new university or college in the system."""
    try:
        inst_id = InstitutionDAO.create_institution(
            name=payload.institution_name,
            location=payload.location,
            institution_type=payload.institution_type,
        )
        return {
            "message": "Institution registered successfully.",
            "institution_id": inst_id,
        }
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))


@router.get("/amenities")
def list_amenities():
    """Retrieves standard hostel amenities catalog."""
    return InstitutionDAO.list_amenities()
