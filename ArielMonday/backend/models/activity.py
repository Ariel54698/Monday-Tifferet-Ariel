"""
Activity log model
"""
from beanie import Document
from typing import Optional, Dict, Any
from datetime import datetime


class ActivityLog(Document):
    """Activity log document model"""
    user_id: str  # User ID who performed the action
    action: str  # Type of action (create, update, delete, etc.)
    entity_type: str  # Type of entity (board, item, etc.)
    entity_id: str  # ID of the entity
    details: Optional[Dict[str, Any]] = None  # Additional details
    created_at: datetime = datetime.utcnow()
    
    class Settings:
        name = "activityLogs"
        indexes = ["user_id", "entity_type", "entity_id", "created_at"]

