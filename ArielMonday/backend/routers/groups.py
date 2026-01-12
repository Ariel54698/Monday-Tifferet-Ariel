"""
Groups router
"""
from fastapi import APIRouter, HTTPException, status, Depends
from typing import List
from datetime import datetime

from schemas.group import GroupCreate, GroupUpdate, GroupResponse
from models.group import Group
from models.board import Board
from models.workspace import Workspace
from models.user import User
from core.security import get_current_user
from utils.activity import create_activity_log

router = APIRouter()


@router.post("", response_model=GroupResponse, status_code=status.HTTP_201_CREATED)
async def create_group(
    group_data: GroupCreate,
    current_user: User = Depends(get_current_user)
):
    """Create a new group (column)"""
    # Verify board access
    board = await Board.get(group_data.board_id)
    if not board:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Board not found"
        )
    
    workspace = await Workspace.get(board.workspace_id)
    if str(current_user.id) not in workspace.member_ids and str(current_user.id) != workspace.owner_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied"
        )
    
    group = Group(**group_data.dict())
    await group.insert()
    
    await create_activity_log(
        user_id=str(current_user.id),
        action="create",
        entity_type="group",
        entity_id=str(group.id),
        details={"name": group.name, "board_id": group.board_id}
    )
    
    return group


@router.get("/board/{board_id}", response_model=List[GroupResponse])
async def get_groups_by_board(
    board_id: str,
    current_user: User = Depends(get_current_user)
):
    """Get all groups for a board"""
    board = await Board.get(board_id)
    if not board:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Board not found"
        )
    
    workspace = await Workspace.get(board.workspace_id)
    if str(current_user.id) not in workspace.member_ids and str(current_user.id) != workspace.owner_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied"
        )
    
    groups = await Group.find(Group.board_id == board_id).sort("position").to_list()
    return groups


@router.get("/{group_id}", response_model=GroupResponse)
async def get_group(
    group_id: str,
    current_user: User = Depends(get_current_user)
):
    """Get a specific group"""
    group = await Group.get(group_id)
    if not group:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Group not found"
        )
    
    # Verify board access
    board = await Board.get(group.board_id)
    workspace = await Workspace.get(board.workspace_id)
    if str(current_user.id) not in workspace.member_ids and str(current_user.id) != workspace.owner_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied"
        )
    
    return group


@router.put("/{group_id}", response_model=GroupResponse)
async def update_group(
    group_id: str,
    group_data: GroupUpdate,
    current_user: User = Depends(get_current_user)
):
    """Update a group"""
    group = await Group.get(group_id)
    if not group:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Group not found"
        )
    
    # Verify board access
    board = await Board.get(group.board_id)
    workspace = await Workspace.get(board.workspace_id)
    if str(current_user.id) not in workspace.member_ids and str(current_user.id) != workspace.owner_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied"
        )
    
    update_data = group_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(group, field, value)
    
    group.updated_at = datetime.utcnow()
    await group.save()
    
    await create_activity_log(
        user_id=str(current_user.id),
        action="update",
        entity_type="group",
        entity_id=str(group.id),
        details=update_data
    )
    
    return group


@router.delete("/{group_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_group(
    group_id: str,
    current_user: User = Depends(get_current_user)
):
    """Delete a group"""
    group = await Group.get(group_id)
    if not group:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Group not found"
        )
    
    # Verify board access
    board = await Board.get(group.board_id)
    workspace = await Workspace.get(board.workspace_id)
    if str(current_user.id) not in workspace.member_ids and str(current_user.id) != workspace.owner_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied"
        )
    
    await group.delete()
    
    await create_activity_log(
        user_id=str(current_user.id),
        action="delete",
        entity_type="group",
        entity_id=str(group_id),
        details={"name": group.name}
    )

