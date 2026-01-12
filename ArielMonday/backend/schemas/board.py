"""
Board Pydantic schemas
"""
from pydantic import BaseModel
from typing import Optional
from datetime import datetime


class BoardBase(BaseModel):
    """Base board schema"""
    name: str
    description: Optional[str] = None


class BoardCreate(BoardBase):
    """Schema for board creation"""
    workspace_id: str


class BoardUpdate(BaseModel):
    """Schema for board update"""
    name: Optional[str] = None
    description: Optional[str] = None


class BoardResponse(BoardBase):
    """Schema for board response"""
    id: str
    workspace_id: str
    owner_id: str
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

