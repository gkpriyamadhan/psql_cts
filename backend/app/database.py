"""
Database configuration and session management.

This module sets up the SQLAlchemy engine, session factory, and base class
for declarative models.

Uses psycopg 3 (psycopg[binary]) as the PostgreSQL driver - compatible with
Python 3.14 on Windows and Amazon Linux 2023 without requiring Microsoft Visual C++ Build Tools.
"""
from sqlalchemy import create_engine, text
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os
from dotenv import load_dotenv
import logging

# Configure logging
logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

# Load environment variables from .env file (local development only)
load_dotenv()

# Get database URL from environment variable
# Format: postgresql+psycopg://username:password@host:port/database_name
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    logger.error("DATABASE_URL environment variable is not set")
    raise ValueError("DATABASE_URL environment variable is not set")

# Security: Never log the actual database URL (contains password)
logger.info("Database configuration loaded successfully")

# Create SQLAlchemy engine
# pool_pre_ping=True helps verify connections before using them (important for AWS RDS)
# pool_size and max_overflow configured for production
engine = create_engine(
    DATABASE_URL,
    pool_pre_ping=True,  # Verify connections before use
    pool_size=5,         # Connection pool size
    max_overflow=10,     # Max connections beyond pool_size
    pool_recycle=3600,   # Recycle connections after 1 hour (important for RDS)
    echo=False           # Set to True for SQL query debugging (disable in production)
)

# Create SessionLocal class for database sessions
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

# Create Base class for declarative models
Base = declarative_base()


def get_db():
    """
    Dependency function to get database session.
    
    Yields:
        Session: SQLAlchemy database session
        
    Usage:
        @app.get("/endpoint")
        def endpoint(db: Session = Depends(get_db)):
            # Use db session here
            pass
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


def test_connection():
    """
    Test database connection.
    
    Returns:
        bool: True if connection successful, False otherwise
    """
    try:
        with engine.connect() as connection:
            result = connection.execute(text("SELECT 1"))
            return result.fetchone()[0] == 1
    except Exception as e:
        print(f"Database connection error: {e}")
        return False
