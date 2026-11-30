"""
Accommodation Request Routes
Implements:
- Student booking & viewing inquiry submissions
- Caretaker request review and status updates (Approve / Reject)
"""
from fastapi import APIRouter, HTTPException, Depends, status
from pydantic import BaseModel, Field
from typing import Optional
from backend.dao.request_dao import RequestDAO
from backend.dependencies import get_current_user_optional

router = APIRouter(tags=["Requests"])


class CreateBookingRequest(BaseModel):
    accommodation_id: int
    request_type: str = Field(..., pattern="^(booking|viewing)$")
    preferred_date: Optional[str] = None
    preferred_time: Optional[str] = None
    message: Optional[str] = None
    request_status: str = "pending"


class UpdateRequestStatus(BaseModel):
    request_status: str = Field(..., pattern="^(pending|approved|rejected|cancelled)$")


@router.post("/requests", status_code=status.HTTP_201_CREATED)
def submit_request(
    payload: CreateBookingRequest,
    user: Optional[dict] = Depends(get_current_user_optional),
):
    """Submits a viewing appointment or room booking request."""
    try:
        user_id = user["sub"] if user else 5  # Default to student Amani Kamau if demo mode
        req_id = RequestDAO.create_request(
            user_id=user_id,
            accommodation_id=payload.accommodation_id,
            request_type=payload.request_type,
            preferred_date=payload.preferred_date,
            preferred_time=payload.preferred_time or payload.preferred_date,
            message=payload.message,
            request_status=payload.request_status,
        )
        return {
            "message": "Viewing / booking request submitted successfully.",
            "request_id": req_id,
        }
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@router.get("/caretaker/requests")
def get_caretaker_requests(user: Optional[dict] = Depends(get_current_user_optional)):
    """Retrieves all viewing/booking inquiries sent to this caretaker's properties."""
    user_id = user["sub"] if user else 4
    return RequestDAO.list_by_caretaker(user_id)


@router.get("/student/requests")
def get_student_requests(user: Optional[dict] = Depends(get_current_user_optional)):
    """Retrieves all viewing/booking inquiries submitted by the student."""
    user_id = user["sub"] if user else 5  # Default to student Amani Kamau if demo mode
    return RequestDAO.list_by_student(user_id)


@router.patch("/requests/{request_id}/status")
def update_request_status(request_id: int, payload: UpdateRequestStatus):
    """Caretaker approves or rejects a student's request."""
    try:
        RequestDAO.update_status(request_id, payload.request_status)
        return {"message": f"Request status updated to {payload.request_status}."}
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
