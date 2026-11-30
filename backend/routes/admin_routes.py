"""
System Administrator Routes
Implements:
- Platform KPI analytics and recent booking activity
- User account auditing and suspension toggles
- Accommodation listing vetting (Approve / Reject / Remove)
"""
from fastapi import APIRouter, HTTPException, Depends, Query, status
from pydantic import BaseModel, Field
from typing import Optional
from backend.db.connection import DatabaseConnection
from backend.dao.user_dao import UserDAO
from backend.dao.accommodation_dao import AccommodationDAO
from backend.dao.request_dao import RequestDAO
from backend.dependencies import get_current_user_optional

router = APIRouter(prefix="/admin", tags=["Admin"])


class ReviewAccommodationRequest(BaseModel):
    decision: str = Field(..., pattern="^(approved|rejected|removed)$")
    review_notes: Optional[str] = None


@router.get("/dashboard")
def get_dashboard_metrics():
    """Returns platform-wide analytical metrics and recent activity for the Admin dashboard."""
    try:
        # Total users
        users_count = DatabaseConnection.execute_query_one("SELECT COUNT(*) AS total FROM users")
        # Pending accommodations
        pending_count = DatabaseConnection.execute_query_one("SELECT COUNT(*) AS total FROM accommodation WHERE approval_status = 'pending'")
        # Active listings
        active_count = DatabaseConnection.execute_query_one("SELECT COUNT(*) AS total FROM accommodation WHERE approval_status = 'approved'")
        # Total institutions
        inst_count = DatabaseConnection.execute_query_one("SELECT COUNT(*) AS total FROM institutions")
        # Recent activity (requests)
        recent_activity = RequestDAO.list_all()[:10]

        return {
            "total_users": users_count["total"] if users_count else 0,
            "pending_accommodations": pending_count["total"] if pending_count else 0,
            "active_listings": active_count["total"] if active_count else 0,
            "total_institutions": inst_count["total"] if inst_count else 0,
            "recent_activity": recent_activity,
        }
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@router.get("/users")
def get_users(role: Optional[str] = Query("all")):
    """Lists registered users, optionally filtered by role."""
    return UserDAO.list_users(role=role)


@router.patch("/users/{user_id}/status")
def toggle_user_status(user_id: int):
    """Toggles user account status between 'active' and 'suspended'."""
    result = UserDAO.toggle_status(user_id)
    if not result:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found.")
    return result


@router.get("/accommodations")
def get_accommodations(status: Optional[str] = Query("all")):
    """Retrieves all accommodations, optionally filtered by approval status."""
    return AccommodationDAO.list_all(status=status)


@router.post("/accommodations/{accommodation_id}/review")
def review_accommodation(
    accommodation_id: int,
    payload: ReviewAccommodationRequest,
    user: Optional[dict] = Depends(get_current_user_optional),
):
    """Records administrative review decision and updates listing status."""
    try:
        admin_id = user["sub"] if user else 3  # Default to Admin User if unauthenticated demo
        AccommodationDAO.review_listing(
            accommodation_id=accommodation_id,
            admin_user_id=admin_id,
            decision=payload.decision,
            review_notes=payload.review_notes,
        )
        return {
            "message": f"Listing has been marked as '{payload.decision}'.",
            "accommodation_id": accommodation_id,
            "decision": payload.decision,
        }
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
