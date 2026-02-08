from fastapi import HTTPException, Request
from fastapi.responses import JSONResponse
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException
from typing import Union
import logging

logger = logging.getLogger(__name__)


class TodoAppException(Exception):
    """Base exception for Todo App"""
    def __init__(self, message: str, status_code: int = 500):
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)


class TaskNotFoundException(TodoAppException):
    """Exception raised when a task is not found"""
    def __init__(self, task_id: int):
        super().__init__(f"Task with id {task_id} not found", 404)


class UnauthorizedException(TodoAppException):
    """Exception raised when user is not authorized"""
    def __init__(self, message: str = "Not authorized"):
        super().__init__(message, 401)


class ValidationException(TodoAppException):
    """Exception raised for validation errors"""
    def __init__(self, message: str):
        super().__init__(message, 400)


async def todo_app_exception_handler(request: Request, exc: TodoAppException):
    """Handle custom TodoApp exceptions"""
    logger.error(f"TodoAppException: {exc.message}")
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": exc.message, "type": exc.__class__.__name__}
    )


async def http_exception_handler(request: Request, exc: Union[HTTPException, StarletteHTTPException]):
    """Handle HTTP exceptions"""
    logger.error(f"HTTPException: {exc.detail}")
    return JSONResponse(
        status_code=exc.status_code,
        content={"detail": str(exc.detail)}
    )


async def validation_exception_handler(request: Request, exc: RequestValidationError):
    """Handle validation errors"""
    logger.error(f"ValidationError: {exc.errors()}")
    return JSONResponse(
        status_code=422,
        content={
            "detail": "Validation error",
            "errors": exc.errors()
        }
    )


async def general_exception_handler(request: Request, exc: Exception):
    """Handle all other exceptions"""
    logger.exception(f"Unhandled exception: {str(exc)}")
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal server error"}
    )