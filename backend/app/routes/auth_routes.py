"""
Authentication routes.

Handles user signup, login, and profile endpoints.
"""
from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from datetime import timedelta
from app.database import get_db
from app.models import User, UserRole
from app.schemas import SignupRequest, LoginRequest, LoginResponse, UserResponse
from app.auth import (
    hash_password,
    authenticate_user,
    create_access_token,
    get_current_user,
    ACCESS_TOKEN_EXPIRE_MINUTES
)

# Create router with prefix and tags
router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


@router.post("/signup", response_model=UserResponse, status_code=status.HTTP_201_CREATED)
def signup(
    signup_data: SignupRequest,
    db: Session = Depends(get_db)
):
    """
    Register a new user account.
    
    Creates a new user with hashed password. Prevents duplicate email registration.
    
    **Steps:**
    1. Check if email already exists
    2. Validate role (ACO or CMS)
    3. Hash the password
    4. Create user in database
    5. Return user information (without password)
    
    **Returns:**
    - User information (id, name, email, role, created_at)
    
    **Errors:**
    - 409: Email already registered
    - 400: Invalid role
    - 500: Internal server error
    """
    try:
        # Check if email already exists
        existing_user = db.query(User).filter(User.email == signup_data.email).first()
        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Email already registered"
            )
        
        # Validate role
        if signup_data.role not in [UserRole.ACO.value, UserRole.CMS.value]:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Invalid role. Must be either '{UserRole.ACO.value}' or '{UserRole.CMS.value}'"
            )
        
        # Hash the password - NEVER store plain-text passwords!
        hashed_password = hash_password(signup_data.password)
        
        # Create new user
        new_user = User(
            name=signup_data.name,
            email=signup_data.email,
            password_hash=hashed_password,
            role=UserRole(signup_data.role)
        )
        
        # Add to database
        db.add(new_user)
        db.commit()
        db.refresh(new_user)
        
        # Return user directly - Pydantic will handle enum conversion with use_enum_values
        return new_user
        
    except HTTPException:
        # Re-raise HTTP exceptions
        raise
    except Exception as e:
        # Log the error but don't expose internal details
        db.rollback()
        print(f"Signup error: {str(e)}")  # Log for debugging
        raise HTTPException(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An error occurred during signup"
        )


@router.post("/login", response_model=LoginResponse)
def login(
    login_data: LoginRequest,
    db: Session = Depends(get_db)
):
    """
    Authenticate user and return JWT access token.
    
    Validates email and password, then generates a JWT token for authenticated requests.
    
    **Steps:**
    1. Verify email and password
    2. Generate JWT access token
    3. Return token and user information
    
    **Returns:**
    - access_token: JWT token for authentication
    - token_type: "bearer"
    - user_id, name, email, role: User information
    
    **Errors:**
    - 401: Invalid email or password
    """
    # Authenticate user
    user = authenticate_user(db, login_data.email, login_data.password)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect email or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Create access token
    access_token_expires = timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    access_token = create_access_token(
        data={"sub": user.email},
        expires_delta=access_token_expires
    )
    
    # Return token and user info
    return LoginResponse(
        access_token=access_token,
        token_type="bearer",
        user_id=user.id,
        name=user.name,
        email=user.email,
        role=user.role.value
    )


@router.get("/me", response_model=UserResponse)
async def get_me(
    current_user: User = Depends(get_current_user)
):
    """
    Get current authenticated user's information.
    
    This is a protected endpoint that requires a valid JWT token.
    Returns the profile of the currently logged-in user.
    
    **Authentication Required:**
    - Include JWT token in Authorization header: `Bearer <token>`
    
    **Returns:**
    - User information (id, name, email, role, created_at)
    
    **Errors:**
    - 401: Invalid or missing token
    
    **How to use in Swagger:**
    1. Click the "Authorize" button (lock icon) at the top right
    2. Enter: `Bearer <your_access_token>`
    3. Click "Authorize"
    4. Try this endpoint
    """
    return current_user
