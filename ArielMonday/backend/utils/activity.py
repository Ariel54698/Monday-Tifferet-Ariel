"""
Activity log utility functions
"""
from models.activity import ActivityLog
from typing import Optional, Dict, Any


async def create_activity_log(
    user_id: str,
    action: str,
    entity_type: str,
    entity_id: str,
    details: Optional[Dict[str, Any]] = None
):
    """Create an activity log entry"""
    log = ActivityLog(
        user_id=user_id,
        action=action,
        entity_type=entity_type,
        entity_id=entity_id,
        details=details
    )
    await log.insert()
    return log

