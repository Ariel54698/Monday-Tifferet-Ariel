"""
Board model
"""
from beanie import Document
from typing import Optional
from datetime import datetime


class Board(Document):
    """Board document model"""
    name: str
    description: Optional[str] = None
    workspace_id: str  # Workspace ID
    owner_id: str  # User ID
    created_at: datetime = datetime.utcnow()
    updated_at: datetime = datetime.utcnow()
    
    class Settings:
        name = "boards"
        indexes = ["workspace_id", "owner_id"]

