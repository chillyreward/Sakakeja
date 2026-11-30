"""
Authentication and Authorization Dependencies for FastAPI.
Extracts and validates Bearer token from incoming request headers.
"""
from typing import Optional, Dict, Any
from fastapi import Header, HTTPException, status
from backend.services.auth_service import AuthService


def get_current_user_optional(authorization: Optional[str] = Header(None)) -> Optional[Dict[str, Any]]:
    """Extracts user claims from Authorization header if present, or returns None."""
    if not authorization or not authorization.startswith("Bearer "):
        return None
    token = authorization[7:].strip()
    return AuthService.verify_token(token)


def get_current_user(authorization: Optional[str] = Header(None)) -> Dict[str, Any]:
    """Requires a valid authenticated user token."""
    user = get_current_user_optional(authorization)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Authentication token is missing or has expired.",
        )
    return user


def require_role(required_role: str):
    """Enforces role-based access control (RBAC)."""
    def role_checker(authorization: Optional[str] = Header(None)) -> Dict[str, Any]:
        user = get_current_user(authorization)
        if user.get("role") != required_role:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail=f"Access denied. Requires role '{required_role}'.",
            )
        return user
    return role_checker
