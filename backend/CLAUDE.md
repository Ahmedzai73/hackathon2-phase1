# Backend Guidelines

## Stack
- FastAPI
- SQLModel (ORM)
- Neon PostgreSQL
- Better Auth for authentication

## Project Structure
- `main.py` - FastAPI app entry point
- `models.py` - SQLModel database models
- `routes/` - API route handlers
- `auth.py` - Authentication and JWT middleware
- `database.py` - Database connection
- `config.py` - Application configuration
- `schemas.py` - Pydantic schemas for request/response

## API Conventions
- All routes under `/api/{user_id}/`
- Return JSON responses
- Use Pydantic models for request/response
- Handle errors with HTTPException
- Apply JWT authentication middleware to protected routes

## Database
- Use SQLModel for all database operations
- Connection string from environment variable: DATABASE_URL
- Use async operations where possible

## Running
uvicorn main:app --reload --port 8000