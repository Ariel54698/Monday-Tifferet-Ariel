"""
Sub-item Pydantic schemas
"""
from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class SubItemBase(BaseModel):
    """Base sub-item schema"""
    name: str


class SubItemCreate(SubItemBase):
    """Schema for sub-item creation"""
    item_id: str


class SubItemUpdate(BaseModel):
    """Schema for sub-item update"""
    name: Optional[str] = None
    is_completed: Optional[bool] = None


class SubItemResponse(SubItemBase):
    """Schema for sub-item response"""
    id: str
    item_id: str
    is_completed: bool
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

