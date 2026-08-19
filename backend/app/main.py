from fastapi import FastAPI, Depends, Request
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session
from app.database import get_db, test_connection, Base, engine
from app.routes.auth_routes import router as auth_router
from app.models import User  # Import models so they're registered with Base
import os
import time
from datetime import datetime

app = FastAPI(
    title="VBC Contract Performance Command Center",
    description="CTS Hackathon Backend API",
    version="1.0.0",
)

# CORS Configuration - Allow React frontend
# In production, replace with specific frontend URL
allowed_origins = os.getenv("CORS_ORIGINS", "http://localhost:3000,http://localhost:5173").split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Request Logging Middleware - See every request in terminal
@app.middleware("http")
async def log_requests(request: Request, call_next):
    """Log all incoming HTTP requests with timestamp and details"""
    start_time = time.time()
    
    # Log request
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    print(f"\n{'='*80}")
    print(f"🔵 [{timestamp}] Incoming Request")
    print(f"{'='*80}")
    print(f"Method: {request.method}")
    print(f"Path: {request.url.path}")
    print(f"Client: {request.client.host}:{request.client.port}")
    print(f"User-Agent: {request.headers.get('user-agent', 'Unknown')[:50]}...")
    
    # Process request
    response = await call_next(request)
    
    # Calculate processing time
    process_time = time.time() - start_time
    
    # Log response
    status_emoji = "✅" if response.status_code < 400 else "❌"
    print(f"{status_emoji} Status: {response.status_code}")
    print(f"⏱️  Processing Time: {process_time:.3f}s")
    print(f"{'='*80}\n")
    
    return response


# Create database tables on startup
# This automatically creates the 'users' table if it doesn't exist
@app.on_event("startup")
def on_startup():
    """
    Run on application startup.
    
    Creates all database tables defined in models.py
    """
    Base.metadata.create_all(bind=engine)
    print("✅ Database tables created successfully")
    print("🚀 Backend is ready to receive requests!")
    print(f"📍 Listening on: http://127.0.0.1:8000")
    print(f"📚 Swagger UI: http://127.0.0.1:8000/docs\n")


# Include authentication routes
app.include_router(auth_router)


@app.get("/")
def root():
    return {
        "message": "VBC Command Center API is running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


@app.get("/db-test")
def database_test():
    """
    Test database connectivity.
    
    Returns connection status and a simple query result.
    """
    connection_ok = test_connection()
    
    if connection_ok:
        return {
            "status": "success",
            "message": "Database connection successful",
            "database": "PostgreSQL",
            "connection": "active"
        }
    else:
        return {
            "status": "error",
            "message": "Database connection failed",
            "database": "PostgreSQL",
            "connection": "failed"
        }


@app.get("/db-session-test")
def database_session_test(db: Session = Depends(get_db)):
    """
    Test database session using the dependency injection pattern.
    
    This endpoint demonstrates how to use the get_db dependency
    for database operations in your routes.
    """
    try:
        # Execute a simple query to test the session
        from sqlalchemy import text
        result = db.execute(text("SELECT current_database(), version()"))
        row = result.fetchone()
        
        return {
            "status": "success",
            "message": "Database session test successful",
            "current_database": row[0],
            "postgres_version": row[1][:50] + "..."  # Truncate for readability
        }
    except Exception as e:
        return {
            "status": "error",
            "message": "Database session test failed",
            "error": str(e)
        }