"""
Boards router
"""
from fastapi import APIRouter, HTTPException, status, Depends
from typing import List
from datetime import datetime

from schemas.board import BoardCreate, BoardUpdate, BoardResponse
from models.board import Board
from models.workspace import Workspace
from models.user import User
from core.security import get_current_user
from utils.activity import create_activity_log

router = APIRouter()


@router.post("", response_model=BoardResponse, status_code=status.HTTP_201_CREATED)
async def create_board(
    board_data: BoardCreate,
    current_user: User = Depends(get_current_user)
):
    """Create a new board"""
    # Verify workspace exists and user has access
    workspace = await Workspace.get(board_data.workspace_id)
    if not workspace:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Workspace not found"
        )
    
    if str(current_user.id) not in workspace.member_ids and str(current_user.id) != workspace.owner_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied to workspace"
        )
    
    board = Board(
        **board_data.dict(),
        owner_id=str(current_user.id)
    )
    await board.insert()
    
    await create_activity_log(
        user_id=str(current_user.id),
        action="create",
        entity_type="board",
        entity_id=str(board.id),
        details={"name": board.name, "workspace_id": board.workspace_id}
    )
    
    return board


@router.get("", response_model=List[BoardResponse])
async def get_boards(
    workspace_id: str = None,
    current_user: User = Depends(get_current_user)
):
    """Get all boards (optionally filtered by workspace)"""
    if workspace_id:
        # Verify workspace access
        workspace = await Workspace.get(workspace_id)
        if not workspace:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Workspace not found"
            )
        
        if str(current_user.id) not in workspace.member_ids and str(current_user.id) != workspace.owner_id:
            raise HTTPException(
                status_code=status.HTTP_403_FORBIDDEN,
                detail="Access denied"
            )
        
        boards = await Board.find(Board.workspace_id == workspace_id).to_list()
    else:
        # Get all boards from workspaces user has access to
        workspaces = await Workspace.find(
            {"$or": [{"owner_id": str(current_user.id)}, {"member_ids": str(current_user.id)}]}
        ).to_list()
        workspace_ids = [str(w.id) for w in workspaces]
        boards = await Board.find({"workspace_id": {"$in": workspace_ids}}).to_list()
    
    return boards


@router.get("/{board_id}", response_model=BoardResponse)
async def get_board(
    board_id: str,
    current_user: User = Depends(get_current_user)
):
    """Get a specific board"""
    board = await Board.get(board_id)
    if not board:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Board not found"
        )
    
    # Verify workspace access
    workspace = await Workspace.get(board.workspace_id)
    if not workspace:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Workspace not found"
        )
    
    if str(current_user.id) not in workspace.member_ids and str(current_user.id) != workspace.owner_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied"
        )
    
    return board


@router.put("/{board_id}", response_model=BoardResponse)
async def update_board(
    board_id: str,
    board_data: BoardUpdate,
    current_user: User = Depends(get_current_user)
):
    """Update a board"""
    board = await Board.get(board_id)
    if not board:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Board not found"
        )
    
    # Verify workspace access
    workspace = await Workspace.get(board.workspace_id)
    if str(current_user.id) not in workspace.member_ids and str(current_user.id) != workspace.owner_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied"
        )
    
    update_data = board_data.dict(exclude_unset=True)
    for field, value in update_data.items():
        setattr(board, field, value)
    
    board.updated_at = datetime.utcnow()
    await board.save()
    
    await create_activity_log(
        user_id=str(current_user.id),
        action="update",
        entity_type="board",
        entity_id=str(board.id),
        details=update_data
    )
    
    return board


@router.delete("/{board_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_board(
    board_id: str,
    current_user: User = Depends(get_current_user)
):
    """Delete a board"""
    board = await Board.get(board_id)
    if not board:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Board not found"
        )
    
    # Verify workspace access
    workspace = await Workspace.get(board.workspace_id)
    if str(current_user.id) not in workspace.member_ids and str(current_user.id) != workspace.owner_id:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Access denied"
        )
    
    await board.delete()
    
    await create_activity_log(
        user_id=str(current_user.id),
        action="delete",
        entity_type="board",
        entity_id=str(board_id),
        details={"name": board.name}
    )

