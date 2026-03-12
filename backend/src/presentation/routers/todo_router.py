from fastapi import APIRouter, Depends

from src.application.schemas.auth import UserResponse
from src.application.schemas.todo import TodoCreate, TodoResponse, TodoUpdate
from src.application.services.todo_service import TodoService
from src.presentation.dependencies import get_current_user, get_todo_service

router = APIRouter(prefix="/api/v1/todos", tags=["todos"])


@router.get("/", response_model=list[TodoResponse])
async def list_todos(
    current_user: UserResponse = Depends(get_current_user),
    todo_service: TodoService = Depends(get_todo_service),
) -> list[TodoResponse]:
    return await todo_service.list_todos(current_user.id)


@router.post("/", response_model=TodoResponse, status_code=201)
async def create_todo(
    data: TodoCreate,
    current_user: UserResponse = Depends(get_current_user),
    todo_service: TodoService = Depends(get_todo_service),
) -> TodoResponse:
    return await todo_service.create_todo(data, current_user.id)


@router.get("/{todo_id}", response_model=TodoResponse)
async def get_todo(
    todo_id: int,
    current_user: UserResponse = Depends(get_current_user),
    todo_service: TodoService = Depends(get_todo_service),
) -> TodoResponse:
    return await todo_service.get_todo(todo_id, current_user.id)


@router.put("/{todo_id}", response_model=TodoResponse)
async def update_todo(
    todo_id: int,
    data: TodoUpdate,
    current_user: UserResponse = Depends(get_current_user),
    todo_service: TodoService = Depends(get_todo_service),
) -> TodoResponse:
    return await todo_service.update_todo(todo_id, data, current_user.id)


@router.delete("/{todo_id}", status_code=204)
async def delete_todo(
    todo_id: int,
    current_user: UserResponse = Depends(get_current_user),
    todo_service: TodoService = Depends(get_todo_service),
) -> None:
    await todo_service.delete_todo(todo_id, current_user.id)
