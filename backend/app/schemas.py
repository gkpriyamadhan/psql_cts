"""
Pydantic schemas for request/response validation.

These schemas define the structure of data coming in (requests)
and going out (responses) from the API endpoints.
"""
from pydantic import BaseModel, EmailStr, Field
from datetime import datetime
from typing import Optional


class UserRole(str):
    """User role validation."""
    ACO = "ACO"
    CMS = "CMS"


class SignupRequest(BaseModel):
    """
    Schema for user signup request.
    
    Validates all required fields for creating a new user account.
    """
    name: str = Field(..., min_length=2, max_length=100, description="User's full name")
    email: EmailStr = Field(..., description="User's email address")
    password: str = Field(..., min_length=8, max_length=100, description="User's password (min 8 characters)")
    role: str = Field(..., description="User role: ACO or CMS")
    
    model_config = {
        "json_schema_extra": {
            "example": {
                "name": "John Doe",
                "email": "john.doe@example.com",
                "password": "securepassword123",
                "role": "ACO"
            }
        }
    }


class LoginRequest(BaseModel):
    """
    Schema for user login request.
    
    Requires email and password for authentication.
    """
    email: EmailStr = Field(..., description="User's email address")
    password: str = Field(..., description="User's password")
    
    model_config = {
        "json_schema_extra": {
            "example": {
                "email": "john.doe@example.com",
                "password": "securepassword123"
            }
        }
    }


class UserResponse(BaseModel):
    """
    Schema for user information in responses.
    
    Never includes password_hash - only safe user data.
    """
    id: int
    name: str
    email: str
    role: str
    created_at: datetime
    
    model_config = {
        "from_attributes": True,  # Allows creating from SQLAlchemy models (Pydantic v2)
        "use_enum_values": True,  # Automatically convert enum to its value
        "json_schema_extra": {
            "example": {
                "id": 1,
                "name": "John Doe",
                "email": "john.doe@example.com",
                "role": "ACO",
                "created_at": "2024-01-15T10:30:00Z"
            }
        }
    }


class LoginResponse(BaseModel):
    """
    Schema for successful login response.
    
    Returns JWT token and user information.
    """
    access_token: str = Field(..., description="JWT access token")
    token_type: str = Field(default="bearer", description="Token type (always 'bearer')")
    user_id: int = Field(..., description="User's unique ID")
    name: str = Field(..., description="User's full name")
    email: str = Field(..., description="User's email")
    role: str = Field(..., description="User's role")
    
    model_config = {
        "json_schema_extra": {
            "example": {
                "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
                "token_type": "bearer",
                "user_id": 1,
                "name": "John Doe",
                "email": "john.doe@example.com",
                "role": "ACO"
            }
        }
    }


class TokenData(BaseModel):
    """
    Schema for data stored in JWT token.
    
    Internal use - not exposed in API responses.
    """
    email: Optional[str] = None
