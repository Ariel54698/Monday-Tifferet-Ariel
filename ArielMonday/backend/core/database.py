"""
Database connection and initialization
"""
from beanie import init_beanie
from motor.motor_asyncio import AsyncIOMotorClient

from core.config import settings
from models.user import User
from models.workspace import Workspace
from models.board import Board
from models.group import Group
from models.item import Item
from models.subitem import SubItem
from models.activity import ActivityLog


async def init_db():
    """Initialize database connection and Beanie"""
    client = AsyncIOMotorClient(settings.MONGODB_URL)
    
    await init_beanie(
        database=client[settings.DATABASE_NAME],
        document_models=[
            User,
            Workspace,
            Board,
            Group,
            Item,
            SubItem,
            ActivityLog,
        ]
    )
    
    print(f"Connected to MongoDB: {settings.DATABASE_NAME}")

