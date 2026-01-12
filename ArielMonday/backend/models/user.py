"""
User model
"""
from beanie import Document
from typing import Optional
from datetime import datetime


class User(Document):
    """User document model"""
    email: str
    username: str
    hashed_password: str
    full_name: Optional[str] = None
    is_active: bool = True
    is_admin: bool = False
    created_at: datetime = datetime.utcnow()
    updated_at: datetime = datetime.utcnow()
    
    class Settings:
        name = "users"
        indexes = ["email", "username"]

