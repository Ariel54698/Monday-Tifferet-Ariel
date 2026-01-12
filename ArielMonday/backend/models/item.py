"""
Item model (tasks)
"""
from beanie import Document
from typing import List, Optional
from datetime import datetime


class Item(Document):
    """Item document model (represents a task)"""
    name: str
    board_id: str  # Board ID
    group_id: str  # Group ID (column)
    owner_id: Optional[str] = None  # User ID
    assigned_user_ids: List[str] = []  # List of User IDs
    status: str = "Not Started"  # Status of the task
    priority: str = "Medium"  # Low, Medium, High
    due_date: Optional[datetime] = None
    notes: Optional[str] = None
    comments: List[dict] = []  # List of comment objects
    file_attachments: List[str] = []  # List of file paths
    created_at: datetime = datetime.utcnow()
    updated_at: datetime = datetime.utcnow()
    
    class Settings:
        name = "items"
        indexes = ["board_id", "group_id", "owner_id", "assigned_user_ids", "status"]

