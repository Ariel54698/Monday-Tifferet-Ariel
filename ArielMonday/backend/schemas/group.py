"""
Group Pydantic schemas
"""
from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class GroupBase(BaseModel):
    """Base group schema"""
    name: str
    color: Optional[str] = None


class GroupCreate(GroupBase):
    """Schema for group creation"""
    board_id: str
    position: Optional[int] = 0


class GroupUpdate(BaseModel):
    """Schema for group update"""
    name: Optional[str] = None
    position: Optional[int] = None
    color: Optional[str] = None


class GroupResponse(GroupBase):
    """Schema for group response"""
    id: str
    board_id: str
    position: int
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

