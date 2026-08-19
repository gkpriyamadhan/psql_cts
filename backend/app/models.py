"""
SQLAlchemy database models.

This module contains all database table definitions.
"""
from sqlalchemy import Column, Integer, String, DateTime, Enum
from sqlalchemy.sql import func
from app.database import Base
import enum


class UserRole(str, enum.Enum):
    """
    User roles for the VBC system.
    
    ACO: Accountable Care Organization
    CMS: Centers for Medicare & Medicaid Services
    """
    ACO = "ACO"
    CMS = "CMS"


class User(Base):
    """
    User model for authentication and authorization.
    
    Stores user credentials and profile information.
    Passwords are always stored as bcrypt hashes, never plain text.
    """
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, unique=True, index=True, nullable=False)
    password_hash = Column(String, nullable=False)
    role = Column(Enum(UserRole), nullable=False)
    created_at = Column(DateTime(timezone=True), server_default=func.now())
    
    def __repr__(self):
        return f"<User(id={self.id}, email={self.email}, role={self.role})>"
