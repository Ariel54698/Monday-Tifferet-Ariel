"""
Workspace Pydantic schemas
"""
from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime


class WorkspaceBase(BaseModel):
    """Base workspace schema"""
    name: str
    description: Optional[str] = None


class WorkspaceCreate(WorkspaceBase):
    """Schema for workspace creation"""
    pass


class WorkspaceUpdate(BaseModel):
    """Schema for workspace update"""
    name: Optional[str] = None
    description: Optional[str] = None
    member_ids: Optional[List[str]] = None


class WorkspaceResponse(WorkspaceBase):
    """Schema for workspace response"""
    id: str
    owner_id: str
    member_ids: List[str]
    created_at: datetime
    updated_at: datetime
    
    class Config:
        from_attributes = True

