"""
Authentication API Routes
Implements:
- Registration with email verification code trigger
- OTP verification and account activation
- Credential validation and JWT session issuance
"""
from fastapi import APIRouter, HTTPException, status
from pydantic import BaseModel, EmailStr, Field
from typing import Optional
from backend.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["Authentication"])


class SignupRequest(BaseModel):
    full_name: str = Field(..., min_length=2, max_length=100)
    email: str = Field(..., max_length=150)
    phone_number: str = Field(..., min_length=5, max_length=15)
    role: str = Field(..., pattern="^(student|caretaker)$")
    password: str = Field(..., min_length=4, max_length=100)


class VerifyOtpRequest(BaseModel):
    email: str
    code: str


class LoginRequest(BaseModel):
    email: str
    password: str


@router.post("/signup", status_code=status.HTTP_200_OK)
def signup(payload: SignupRequest):
    """
    Step 1 of registration:
    Validates user parameters, checks for existing emails, and sends verification OTP.
    """
    try:
        code = AuthService.initiate_signup(payload.model_dump())
        return {
            "message": f"Verification code sent to {payload.email}. (Demo OTP: {code})",
            "email": payload.email,
        }
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@router.post("/verify-otp", status_code=status.HTTP_200_OK)
def verify_otp(payload: VerifyOtpRequest):
    """
    Step 2 of registration:
    Verifies 6-digit confirmation code, creates MySQL user, and returns session token.
    """
    try:
        session = AuthService.confirm_signup(payload.email, payload.code)
        return session
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))


@router.post("/login", status_code=status.HTTP_200_OK)
def login(payload: LoginRequest):
    """
    Verifies user credentials against MySQL and returns access token and role.
    """
    try:
        session = AuthService.authenticate(payload.email, payload.password)
        return session
    except PermissionError as e:
        raise HTTPException(status_code=status.HTTP_403_FORBIDDEN, detail=str(e))
    except ValueError as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(e))
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_500_INTERNAL_SERVER_ERROR, detail=str(e))
