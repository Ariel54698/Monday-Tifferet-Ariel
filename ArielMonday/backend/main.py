"""
Main FastAPI application entry point
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from core.config import settings
from core.database import init_db
from routers import auth, workspaces, boards, groups, items, subitems, activity


@asynccontextmanager
async def lifespan(app: FastAPI):
    """Initialize database on startup"""
    await init_db()
    yield


app = FastAPI(
    title="Monday.com Clone API",
    description="Task and project management API",
    version="1.0.0",
    lifespan=lifespan
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/api/auth", tags=["Authentication"])
app.include_router(workspaces.router, prefix="/api/workspaces", tags=["Workspaces"])
app.include_router(boards.router, prefix="/api/boards", tags=["Boards"])
app.include_router(groups.router, prefix="/api/groups", tags=["Groups"])
app.include_router(items.router, prefix="/api/items", tags=["Items"])
app.include_router(subitems.router, prefix="/api/subitems", tags=["Sub-items"])
app.include_router(activity.router, prefix="/api/activity", tags=["Activity"])


@app.get("/")
async def root():
    return {"message": "Monday.com Clone API", "version": "1.0.0"}


@app.get("/health")
async def health_check():
    return {"status": "healthy"}

