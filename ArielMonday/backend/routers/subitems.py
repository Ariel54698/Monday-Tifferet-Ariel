"""
Sub-items router
"""
from fastapi import APIRouter, HTTPException, status, Depends
from typing import List
from datetime import datetime

from schemas.subitem import SubItemCreate, SubItemUpdate, SubItemResponse
from models.subitem import SubItem
from models.item import Item
from models.board import Board
from models.workspace import Workspace
from models.user import User
from core.security import get_current_user
from utils.activity import create_activity_log

router = APIRouter()


@router.post("", response_model=SubItemResponse, status_code=status.HTTP_201_CREATED)
async def create_subitem(
    subitem_data: SubItemCreate,
    current_user: User = Depends(get_current_user)
):
    """Create a new sub-item"""
    # Verify item access
    item = await Item.get(subitem_data.item_id)
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found"
        )
    
    board = await Board.get(item.board_id)
    workspace = await Workspace.get(board.workspace_id)
    if str(current_user.id) not in workspace.member_ids and str(current_user.id) != workspace.owner_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied"
        )
    
    subitem = SubItem(**subitem_data.dict())
    await subitem.insert()
    
    await create_activity_log(
        user_id=str(current_user.id),
        action="create",
        entity_type="subitem",
        entity_id=str(subitem.id),
        details={"name": subitem.name, "item_id": subitem.item_id}
    )
    
    return subitem


@router.get("/item/{item_id}", response_model=List[SubItemResponse])
async def get_subitems_by_item(
    item_id: str,
    current_user: User = Depends(get_current_user)
):
    """Get all sub-items for an item"""
    item = await Item.get(item_id)
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found"
        )
    
    board = await Board.get(item.board_id)
    workspace = await Workspace.get(board.workspace_id)
    if str(current_user.id) not in workspace.member_ids and str(current_user.id) != workspace.owner_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied"
        )
    
    subitems = await SubItem.find(SubItem.item_id == item_id).to_list()
    return subitems


@router.get("/{subitem_id}", response_model=SubItemResponse)
async def get_subitem(
    subitem_id: str,
    current_user: User = Depends(get_current_user)
):
    """Get a specific sub-item"""
    subitem = await SubItem.get(subitem_id)
    if not subitem:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sub-item not found"
        )
    
    # Verify item access
    item = await Item.get(subitem.item_id)
    board = await Board.get(item.board_id)
    workspace = await Workspace.get(board.workspace_id)
    if str(current_user.id) not in workspace.member_ids and str(current_user.id) != workspace.owner_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied"
        )
    
    return subitem


@router.put("/{subitem_id}", response_model=SubItemResponse)
async def update_subitem(
    subitem_id: str,
    subitem_data: SubItemUpdate,
    current_user: User = Depends(get_current_user)
):
    """Update a sub-item"""
    subitem = await SubItem.get(subitem_id)
    if not subitem:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sub-item not found"
        )
    
    # Verify item access
    item = await Item.get(subitem.item_id)
    board = await Board.get(item.board_id)
    workspace = await Workspace.get(board.workspace_id)
    if str(current_user.id) not in workspace.member_ids and str(current_user.id) != workspace.owner_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied"
        )
    
    update_data = subitem_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(subitem, field, value)
    
    subitem.updated_at = datetime.utcnow()
    await subitem.save()
    
    await create_activity_log(
        user_id=str(current_user.id),
        action="update",
        entity_type="subitem",
        entity_id=str(subitem.id),
        details=update_data
    )
    
    return subitem


@router.delete("/{subitem_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_subitem(
    subitem_id: str,
    current_user: User = Depends(get_current_user)
):
    """Delete a sub-item"""
    subitem = await SubItem.get(subitem_id)
    if not subitem:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Sub-item not found"
        )
    
    # Verify item access
    item = await Item.get(subitem.item_id)
    board = await Board.get(item.board_id)
    workspace = await Workspace.get(board.workspace_id)
    if str(current_user.id) not in workspace.member_ids and str(current_user.id) != workspace.owner_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied"
        )
    
    await subitem.delete()
    
    await create_activity_log(
        user_id=str(current_user.id),
        action="delete",
        entity_type="subitem",
        entity_id=str(subitem_id),
        details={"name": subitem.name}
    )

