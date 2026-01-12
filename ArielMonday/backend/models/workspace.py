"""
Workspace model
"""
from beanie import Document
from typing import List, Optional
from datetime import datetime


class Workspace(Document):
    """Workspace document model"""
    name: str
    description: Optional[str] = None
    owner_id: str  # User ID
    member_ids: List[str] = []  # List of User IDs
    created_at: datetime = datetime.utcnow()
    updated_at: datetime = datetime.utcnow()
    
    class Settings:
        name = "workspaces"
        indexes = ["owner_id", "member_ids"]

