"""
Workspaces router
"""
from fastapi import APIRouter, HTTPException, status, Depends
from typing import List
from datetime import datetime

from schemas.workspace import WorkspaceCreate, WorkspaceUpdate, WorkspaceResponse
from models.workspace import Workspace
from models.user import User
from core.security import get_current_user
from utils.activity import create_activity_log

router = APIRouter()


@router.post("", response_model=WorkspaceResponse, status_code=status.HTTP_201_CREATED)
async def create_workspace(
    workspace_data: WorkspaceCreate,
    current_user: User = Depends(get_current_user)
):
    """Create a new workspace"""
    workspace = Workspace(
        **workspace_data.dict(),
        owner_id=str(current_user.id),
        member_ids=[str(current_user.id)]
    )
    await workspace.insert()
    
    await create_activity_log(
        user_id=str(current_user.id),
        action="create",
        entity_type="workspace",
        entity_id=str(workspace.id),
        details={"name": workspace.name}
    )
    
    return workspace


@router.get("", response_model=List[WorkspaceResponse])
async def get_workspaces(current_user: User = Depends(get_current_user)):
    """Get all workspaces for current user"""
    workspaces = await Workspace.find(
        {"$or": [{"owner_id": str(current_user.id)}, {"member_ids": str(current_user.id)}]}
    ).to_list()
    return workspaces


@router.get("/{workspace_id}", response_model=WorkspaceResponse)
async def get_workspace(
    workspace_id: str,
    current_user: User = Depends(get_current_user)
):
    """Get a specific workspace"""
    workspace = await Workspace.get(workspace_id)
    if not workspace:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Workspace not found"
        )
    
    # Check if user has access
    if str(current_user.id) not in workspace.member_ids and str(current_user.id) != workspace.owner_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied"
        )
    
    return workspace


@router.put("/{workspace_id}", response_model=WorkspaceResponse)
async def update_workspace(
    workspace_id: str,
    workspace_data: WorkspaceUpdate,
    current_user: User = Depends(get_current_user)
):
    """Update a workspace"""
    workspace = await Workspace.get(workspace_id)
    if not workspace:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Workspace not found"
        )
    
    # Check if user is owner
    if str(current_user.id) != workspace.owner_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only workspace owner can update"
        )
    
    update_data = workspace_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(workspace, field, value)
    
    workspace.updated_at = datetime.utcnow()
    await workspace.save()
    
    await create_activity_log(
        user_id=str(current_user.id),
        action="update",
        entity_type="workspace",
        entity_id=str(workspace.id),
        details=update_data
    )
    
    return workspace


@router.delete("/{workspace_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_workspace(
    workspace_id: str,
    current_user: User = Depends(get_current_user)
):
    """Delete a workspace"""
    workspace = await Workspace.get(workspace_id)
    if not workspace:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Workspace not found"
        )
    
    # Check if user is owner
    if str(current_user.id) != workspace.owner_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Only workspace owner can delete"
        )
    
    await workspace.delete()
    
    await create_activity_log(
        user_id=str(current_user.id),
        action="delete",
        entity_type="workspace",
        entity_id=str(workspace.id),
        details={"name": workspace.name}
    )

