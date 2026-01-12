"""
Sub-item model
"""
from beanie import Document
from typing import Optional
from datetime import datetime


class SubItem(Document):
    """Sub-item document model (subtasks)"""
    name: str
    item_id: str  # Parent Item ID
    is_completed: bool = False
    created_at: datetime = datetime.utcnow()
    updated_at: datetime = datetime.utcnow()
    
    class Settings:
        name = "subitems"
        indexes = ["item_id"]

