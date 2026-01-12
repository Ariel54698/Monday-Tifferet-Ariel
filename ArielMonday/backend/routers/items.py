"""
Items router
"""
from fastapi import APIRouter, HTTPException, status, Depends, Query
from typing import List, Optional
from datetime import datetime

from schemas.item import ItemCreate, ItemUpdate, ItemResponse, CommentCreate
from models.item import Item
from models.board import Board
from models.workspace import Workspace
from models.user import User
from core.security import get_current_user
from utils.activity import create_activity_log

router = APIRouter()


@router.post("", response_model=ItemResponse, status_code=status.HTTP_201_CREATED)
async def create_item(
    item_data: ItemCreate,
    current_user: User = Depends(get_current_user)
):
    """Create a new item (task)"""
    # Verify board access
    board = await Board.get(item_data.board_id)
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
    
    item = Item(
        **item_data.dict(),
        owner_id=str(current_user.id)
    )
    await item.insert()
    
    await create_activity_log(
        user_id=str(current_user.id),
        action="create",
        entity_type="item",
        entity_id=str(item.id),
        details={"name": item.name, "board_id": item.board_id}
    )
    
    return item


@router.get("", response_model=List[ItemResponse])
async def get_items(
    board_id: Optional[str] = Query(None),
    group_id: Optional[str] = Query(None),
    status: Optional[str] = Query(None),
    assigned_to: Optional[str] = Query(None),
    current_user: User = Depends(get_current_user)
):
    """Get items with optional filtering"""
    query = {}
    
    if board_id:
        # Verify board access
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
        query["board_id"] = board_id
    
    if group_id:
        query["group_id"] = group_id
    
    if status:
        query["status"] = status
    
    if assigned_to:
        query["assigned_user_ids"] = assigned_to
    
    items = await Item.find(query).to_list()
    return items


@router.get("/{item_id}", response_model=ItemResponse)
async def get_item(
    item_id: str,
    current_user: User = Depends(get_current_user)
):
    """Get a specific item"""
    item = await Item.get(item_id)
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found"
        )
    
    # Verify board access
    board = await Board.get(item.board_id)
    workspace = await Workspace.get(board.workspace_id)
    if str(current_user.id) not in workspace.member_ids and str(current_user.id) != workspace.owner_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied"
        )
    
    return item


@router.put("/{item_id}", response_model=ItemResponse)
async def update_item(
    item_id: str,
    item_data: ItemUpdate,
    current_user: User = Depends(get_current_user)
):
    """Update an item"""
    item = await Item.get(item_id)
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found"
        )
    
    # Verify board access
    board = await Board.get(item.board_id)
    workspace = await Workspace.get(board.workspace_id)
    if str(current_user.id) not in workspace.member_ids and str(current_user.id) != workspace.owner_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied"
        )
    
    update_data = item_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(item, field, value)
    
    item.updated_at = datetime.utcnow()
    await item.save()
    
    await create_activity_log(
        user_id=str(current_user.id),
        action="update",
        entity_type="item",
        entity_id=str(item.id),
        details=update_data
    )
    
    return item


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_item(
    item_id: str,
    current_user: User = Depends(get_current_user)
):
    """Delete an item"""
    item = await Item.get(item_id)
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found"
        )
    
    # Verify board access
    board = await Board.get(item.board_id)
    workspace = await Workspace.get(board.workspace_id)
    if str(current_user.id) not in workspace.member_ids and str(current_user.id) != workspace.owner_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied"
        )
    
    await item.delete()
    
    await create_activity_log(
        user_id=str(current_user.id),
        action="delete",
        entity_type="item",
        entity_id=str(item_id),
        details={"name": item.name}
    )


@router.post("/{item_id}/comments", response_model=ItemResponse)
async def add_comment(
    item_id: str,
    comment_data: CommentCreate,
    current_user: User = Depends(get_current_user)
):
    """Add a comment to an item"""
    item = await Item.get(item_id)
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found"
        )
    
    # Verify board access
    board = await Board.get(item.board_id)
    workspace = await Workspace.get(board.workspace_id)
    if str(current_user.id) not in workspace.member_ids and str(current_user.id) != workspace.owner_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied"
        )
    
    comment = {
        "text": comment_data.text,
        "user_id": str(current_user.id),
        "created_at": datetime.utcnow().isoformat()
    }
    item.comments.append(comment)
    item.updated_at = datetime.utcnow()
    await item.save()
    
    await create_activity_log(
        user_id=str(current_user.id),
        action="comment",
        entity_type="item",
        entity_id=str(item.id),
        details={"comment": comment_data.text}
    )
    
    return item


@router.post("/{item_id}/assign", response_model=ItemResponse)
async def assign_user(
    item_id: str,
    user_id: str = Query(...),
    current_user: User = Depends(get_current_user)
):
    """Assign a user to an item"""
    item = await Item.get(item_id)
    if not item:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Item not found"
        )
    
    # Verify user exists
    user = await User.get(user_id)
    if not user:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="User not found"
        )
    
    # Verify board access
    board = await Board.get(item.board_id)
    workspace = await Workspace.get(board.workspace_id)
    if str(current_user.id) not in workspace.member_ids and str(current_user.id) != workspace.owner_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied"
        )
    
    if user_id not in item.assigned_user_ids:
        item.assigned_user_ids.append(user_id)
        item.updated_at = datetime.utcnow()
        await item.save()
        
        await create_activity_log(
            user_id=str(current_user.id),
            action="assign",
            entity_type="item",
            entity_id=str(item.id),
            details={"assigned_user_id": user_id}
        )
    
    return item

