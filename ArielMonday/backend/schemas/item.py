"""
Item Pydantic schemas
"""
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class CommentCreate(BaseModel):
    """Schema for comment creation"""
    text: str


class CommentResponse(BaseModel):
    """Schema for comment response"""
    text: str
    user_id: str
    created_at: datetime


class ItemBase(BaseModel):
    """Base item schema"""
    name: str
    notes: Optional[str] = None


class ItemCreate(ItemBase):
    """Schema for item creation"""
    board_id: str
    group_id: str
    status: Optional[str] = "Not Started"
    priority: Optional[str] = "Medium"
    due_date: Optional[datetime] = None


class ItemUpdate(BaseModel):
    """Schema for item update"""
    name: Optional[str] = None
    group_id: Optional[str] = None
    status: Optional[str] = None
    priority: Optional[str] = None
    due_date: Optional[datetime] = None
    notes: Optional[str] = None
    assigned_user_ids: Optional[List[str]] = None


class ItemResponse(ItemBase):
    """Schema for item response"""
    id: str
    board_id: str
    group_id: str
    owner_id: Optional[str]
    assigned_user_ids: List[str]
    status: str
    priority: str
    due_date: Optional[datetime]
    comments: List[dict]
    file_attachments: List[str]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

