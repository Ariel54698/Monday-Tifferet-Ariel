"""
Activity log router
"""
from fastapi import APIRouter, HTTPException, status, Depends, Query
from typing import List, Optional

from schemas.activity import ActivityLogResponse
from models.activity import ActivityLog
from models.user import User
from core.security import get_current_user

router = APIRouter()


@router.get("", response_model=List[ActivityLogResponse])
async def get_activity_logs(
    entity_type: Optional[str] = Query(None),
    entity_id: Optional[str] = Query(None),
    limit: int = Query(50, le=100),
    current_user: User = Depends(get_current_user)
):
    """Get activity logs with optional filtering"""
    query = {}
    
    if entity_type:
        query["entity_type"] = entity_type
    
    if entity_id:
        query["entity_id"] = entity_id
    
    logs = await ActivityLog.find(query).sort("-created_at").limit(limit).to_list()
    return logs


@router.get("/{log_id}", response_model=ActivityLogResponse)
async def get_activity_log(
    log_id: str,
    current_user: User = Depends(get_current_user)
):
    """Get a specific activity log"""
    log = await ActivityLog.get(log_id)
    if not log:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Activity log not found"
        )
    
    return log

