from fastapi import APIRouter, Depends, HTTPException, status
from sqlmodel import Session, select
from typing import List
from ...deps import get_db
from ...models import Task, User
from ...auth import get_current_user
from ...schemas import TaskCreate, TaskRead, TaskUpdate, TaskResponse
from ...exceptions import TaskNotFoundException, UnauthorizedException, ValidationException

router = APIRouter()


@router.get("/", response_model=List[TaskRead])
async def read_tasks(
    user_id: str,
    current_user_id: str = Depends(get_current_user),
    session: Session = Depends(get_db),
    skip: int = 0,
    limit: int = 100,
    status_filter: str = "all"  # all, pending, completed
):
    """
    Retrieve tasks for the current user.
    """
    # Ensure user can only access their own tasks
    if user_id != current_user_id:
        raise UnauthorizedException("Not authorized to access these tasks")

    # Build query based on status filter
    query = select(Task).where(Task.user_id == user_id)

    if status_filter == "pending":
        query = query.where(Task.completed == False)
    elif status_filter == "completed":
        query = query.where(Task.completed == True)

    query = query.offset(skip).limit(limit)

    tasks = session.exec(query).all()

    return tasks


@router.get("/{task_id}", response_model=TaskRead)
async def read_task(
    user_id: str,
    task_id: int,
    current_user_id: str = Depends(get_current_user),
    session: Session = Depends(get_db)
):
    """
    Get a specific task by ID.
    """
    # Ensure user can only access their own tasks
    if user_id != current_user_id:
        raise UnauthorizedException("Not authorized to access this task")

    # Find the task
    task = session.exec(
        select(Task).where(
            Task.id == task_id,
            Task.user_id == user_id
        )
    ).first()

    if not task:
        raise TaskNotFoundException(task_id)

    return task


@router.post("/", response_model=TaskRead)
async def create_task(
    user_id: str,
    task_in: TaskCreate,
    current_user_id: str = Depends(get_current_user),
    session: Session = Depends(get_db)
):
    """
    Create a new task for the current user.
    """
    # Ensure user can only create tasks for themselves
    if user_id != current_user_id:
        raise UnauthorizedException("Not authorized to create tasks for this user")

    # Validate title length
    if len(task_in.title) < 1 or len(task_in.title) > 200:
        raise ValidationException("Title must be between 1 and 200 characters")

    # Validate description length
    if task_in.description and len(task_in.description) > 1000:
        raise ValidationException("Description must be less than 1000 characters")

    # Create task object
    task = Task(
        title=task_in.title,
        description=task_in.description,
        completed=task_in.completed,
        user_id=user_id
    )

    session.add(task)
    session.commit()
    session.refresh(task)

    return task


@router.put("/{task_id}", response_model=TaskRead)
async def update_task(
    user_id: str,
    task_id: int,
    task_in: TaskUpdate,
    current_user_id: str = Depends(get_current_user),
    session: Session = Depends(get_db)
):
    """
    Update a specific task.
    """
    # Ensure user can only update their own tasks
    if user_id != current_user_id:
        raise UnauthorizedException("Not authorized to update this task")

    # Find the task
    task = session.exec(
        select(Task).where(
            Task.id == task_id,
            Task.user_id == user_id
        )
    ).first()

    if not task:
        raise TaskNotFoundException(task_id)

    # Validate title length if provided
    if task_in.title is not None:
        if len(task_in.title) < 1 or len(task_in.title) > 200:
            raise ValidationException("Title must be between 1 and 200 characters")

    # Validate description length if provided
    if task_in.description is not None and len(task_in.description) > 1000:
        raise ValidationException("Description must be less than 1000 characters")

    # Update the task with provided values
    update_data = task_in.model_dump(exclude_unset=True)
    for field, value in update_data.items():
        setattr(task, field, value)

    session.add(task)
    session.commit()
    session.refresh(task)

    return task


@router.delete("/{task_id}")
async def delete_task(
    user_id: str,
    task_id: int,
    current_user_id: str = Depends(get_current_user),
    session: Session = Depends(get_db)
):
    """
    Delete a specific task.
    """
    # Ensure user can only delete their own tasks
    if user_id != current_user_id:
        raise UnauthorizedException("Not authorized to delete this task")

    # Find the task
    task = session.exec(
        select(Task).where(
            Task.id == task_id,
            Task.user_id == user_id
        )
    ).first()

    if not task:
        raise TaskNotFoundException(task_id)

    session.delete(task)
    session.commit()

    return {"message": "Task deleted successfully"}


@router.patch("/{task_id}/complete")
async def toggle_task_completion(
    user_id: str,
    task_id: int,
    current_user_id: str = Depends(get_current_user),
    session: Session = Depends(get_db)
):
    """
    Toggle the completion status of a specific task.
    """
    # Ensure user can only update their own tasks
    if user_id != current_user_id:
        raise UnauthorizedException("Not authorized to update this task")

    # Find the task
    task = session.exec(
        select(Task).where(
            Task.id == task_id,
            Task.user_id == user_id
        )
    ).first()

    if not task:
        raise TaskNotFoundException(task_id)

    # Toggle the completion status
    task.completed = not task.completed
    session.add(task)
    session.commit()
    session.refresh(task)

    return {"id": task.id, "completed": task.completed, "title": task.title}