"""
Group model (columns in a board)
"""
from beanie import Document
from typing import Optional
from datetime import datetime


class Group(Document):
    """Group document model (represents a column in a board)"""
    name: str
    board_id: str  # Board ID
    position: int = 0  # Order in board
    color: Optional[str] = None
    created_at: datetime = datetime.utcnow()
    updated_at: datetime = datetime.utcnow()
    
    class Settings:
        name = "groups"
        indexes = ["board_id"]

