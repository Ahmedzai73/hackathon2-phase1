# Phase II: Todo Full-Stack Web Application Specification

## Overview
Transform the console todo app from Phase I into a modern multi-user web application with persistent storage using Next.js, FastAPI, SQLModel, and Neon PostgreSQL.

## Requirements
- Implement all 5 Basic Level features as a web application
- Create RESTful API endpoints
- Build responsive frontend interface
- Store data in Neon Serverless PostgreSQL database
- Authentication – Implement user signup/signin using Better Auth

## Technology Stack
- Frontend: Next.js 16+ (App Router)
- Backend: Python FastAPI
- ORM: SQLModel
- Database: Neon Serverless PostgreSQL
- Spec-Driven: Claude Code + Spec-Kit Plus
- Authentication: Better Auth

## API Endpoints
| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | /api/{user_id}/tasks | List all tasks |
| POST | /api/{user_id}/tasks | Create a new task |
| GET | /api/{user_id}/tasks/{id} | Get task details |
| PUT | /api/{user_id}/tasks/{id} | Update a task |
| DELETE | /api/{user_id}/tasks/{id} | Delete a task |
| PATCH | /api/{user_id}/tasks/{id}/complete | Toggle completion |

## Authentication Requirements
- Better Auth configured to issue JWT tokens
- Frontend API calls include JWT token in Authorization header
- Backend middleware verifies JWT and extracts user
- All API routes filter data by authenticated user's ID
- Shared secret key (BETTER_AUTH_SECRET) used by both frontend and backend

## Database Schema
### Users table (managed by Better Auth)
- id: string (primary key)
- email: string (unique)
- name: string
- created_at: timestamp

### Tasks table
- id: integer (primary key)
- user_id: string (foreign key -> users.id)
- title: string (not null)
- description: text (nullable)
- completed: boolean (default false)
- created_at: timestamp
- updated_at: timestamp

## Frontend Requirements
- Responsive design using Tailwind CSS
- Task listing with status indicators
- Form for adding/updating tasks
- Ability to mark tasks as complete/incomplete
- Ability to delete tasks
- Proper error handling and user feedback

## Backend Requirements
- FastAPI application with proper error handling
- SQLModel for database operations
- JWT authentication middleware
- Input validation for all endpoints
- Proper HTTP status codes
- API documentation via Swagger/OpenAPI

## Security Requirements
- All endpoints require valid JWT token
- Requests without token receive 401 Unauthorized
- Each user only sees/modifies their own tasks
- Task ownership enforced on every operation