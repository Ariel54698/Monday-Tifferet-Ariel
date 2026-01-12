"""
Seed initial data for the application
"""
import asyncio
from datetime import datetime, timedelta

from core.database import init_db
from core.security import get_password_hash
from models.user import User
from models.workspace import Workspace
from models.board import Board
from models.group import Group
from models.item import Item
from models.subitem import SubItem


async def seed_data():
    """Seed initial admin user and example data"""
    await init_db()
    
    # Create admin user
    admin_email = "admin@example.com"
    admin = await User.find_one(User.email == admin_email)
    
    if not admin:
        admin = User(
            email=admin_email,
            username="admin",
            full_name="Admin User",
            hashed_password=get_password_hash("admin123"),
            is_admin=True,
            is_active=True
        )
        await admin.insert()
        print(f"Created admin user: {admin_email} / admin123")
    else:
        print(f"Admin user already exists: {admin_email}")
    
    # Create test user
    test_email = "test@example.com"
    test_user = await User.find_one(User.email == test_email)
    
    if not test_user:
        test_user = User(
            email=test_email,
            username="testuser",
            full_name="Test User",
            hashed_password=get_password_hash("test123"),
            is_active=True
        )
        await test_user.insert()
        print(f"Created test user: {test_email} / test123")
    else:
        print(f"Test user already exists: {test_email}")
    
    # Create example workspace
    workspace = await Workspace.find_one(Workspace.name == "Example Workspace")
    if not workspace:
        workspace = Workspace(
            name="Example Workspace",
            description="An example workspace for demonstration",
            owner_id=str(admin.id),
            member_ids=[str(admin.id), str(test_user.id)]
        )
        await workspace.insert()
        print("Created example workspace")
    
    # Create example board
    board = await Board.find_one(Board.name == "Example Board")
    if not board:
        board = Board(
            name="Example Board",
            description="An example board with tasks",
            workspace_id=str(workspace.id),
            owner_id=str(admin.id)
        )
        await board.insert()
        print("Created example board")
        
        # Create groups (columns)
        groups_data = [
            {"name": "Not Started", "position": 0, "color": "#ff6b6b"},
            {"name": "In Progress", "position": 1, "color": "#4ecdc4"},
            {"name": "Done", "position": 2, "color": "#95e1d3"},
        ]
        
        groups = []
        for group_data in groups_data:
            group = Group(
                name=group_data["name"],
                position=group_data["position"],
                color=group_data["color"],
                board_id=str(board.id)
            )
            await group.insert()
            groups.append(group)
            print(f"Created group: {group.name}")
        
        # Create example items (tasks)
        items_data = [
            {
                "name": "Setup project",
                "status": "Done",
                "priority": "High",
                "group": "Done",
                "notes": "Initial project setup completed"
            },
            {
                "name": "Design database schema",
                "status": "In Progress",
                "priority": "High",
                "group": "In Progress",
                "notes": "Working on MongoDB schema design"
            },
            {
                "name": "Implement authentication",
                "status": "Not Started",
                "priority": "Medium",
                "group": "Not Started",
                "notes": "JWT authentication with bcrypt"
            },
        ]
        
        for item_data in items_data:
            group = next(g for g in groups if g.name == item_data["group"])
            item = Item(
                name=item_data["name"],
                board_id=str(board.id),
                group_id=str(group.id),
                owner_id=str(admin.id),
                assigned_user_ids=[str(admin.id)],
                status=item_data["status"],
                priority=item_data["priority"],
                notes=item_data["notes"],
                due_date=datetime.utcnow() + timedelta(days=7)
            )
            await item.insert()
            print(f"Created item: {item.name}")
            
            # Create sub-items for first item
            if item.name == "Setup project":
                subitems_data = [
                    "Initialize repository",
                    "Setup development environment",
                    "Configure CI/CD"
                ]
                for subitem_name in subitems_data:
                    subitem = SubItem(
                        name=subitem_name,
                        item_id=str(item.id),
                        is_completed=True
                    )
                    await subitem.insert()
                    print(f"Created sub-item: {subitem_name}")
    
    print("\n✅ Seed data completed!")


if __name__ == "__main__":
    asyncio.run(seed_data())

