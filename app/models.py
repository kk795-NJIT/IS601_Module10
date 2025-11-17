"""
SQLAlchemy models for the application.
"""
from datetime import datetime
from sqlalchemy import Column, Integer, String, DateTime, func
import uuid

from app.database import Base


class User(Base):
    """
    User model with secure password storage and unique constraints.
    
    Attributes:
        id: Integer primary key (auto-increment)
        username: Unique username (max 50 chars)
        email: Unique email address (max 100 chars)
        password_hash: Hashed password using bcrypt
        created_at: Timestamp when user was created
    """
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(50), unique=True, nullable=False, index=True)
    email = Column(String(100), unique=True, nullable=False, index=True)
    password_hash = Column(String(255), nullable=False)
    created_at = Column(DateTime, server_default=func.now(), nullable=False)

    def __repr__(self) -> str:
        return f"<User(id={self.id}, username={self.username}, email={self.email})>"
