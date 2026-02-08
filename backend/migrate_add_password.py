"""
Migration script to add hashed_password column to users table
Run this once to update the database schema
"""
import asyncio
from sqlalchemy import text
from backend.database import engine


async def migrate():
    async with engine.begin() as conn:
        # Check if column exists
        result = await conn.execute(text("""
            SELECT column_name
            FROM information_schema.columns
            WHERE table_name='users' AND column_name='hashed_password'
        """))

        if result.fetchone() is None:
            # Add hashed_password column
            await conn.execute(text("""
                ALTER TABLE users
                ADD COLUMN hashed_password VARCHAR(255)
            """))
            print("Added hashed_password column to users table")
        else:
            print("hashed_password column already exists")


if __name__ == "__main__":
    asyncio.run(migrate())
    print("Migration complete!")
