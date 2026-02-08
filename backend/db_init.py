"""
Database initialization module
"""
from .database import engine
from . import models
from sqlmodel import SQLModel
from sqlalchemy.ext.asyncio import AsyncEngine

async def create_tables():
    """
    Create all tables in the database
    """
    async with engine.begin() as conn:
        await conn.run_sync(SQLModel.metadata.create_all)