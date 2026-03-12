from datetime import datetime

from src.application.schemas.todo import TodoCreate, TodoResponse, TodoUpdate
from src.domain.exceptions import EntityNotFoundError
from src.domain.models.todo import Todo
from src.domain.repositories.todo_repository import TodoRepository


class TodoService:
    def __init__(self, todo_repository: TodoRepository) -> None:
        self._todo_repository = todo_repository

    async def list_todos(self, user_id: int) -> list[TodoResponse]:
        todos = await self._todo_repository.find_by_user_id(user_id)
        return [TodoResponse.model_validate(todo) for todo in todos]

    async def get_todo(self, todo_id: int, user_id: int) -> TodoResponse:
        todo = await self._get_user_todo(todo_id, user_id)
        return TodoResponse.model_validate(todo)

    async def create_todo(self, data: TodoCreate, user_id: int) -> TodoResponse:
        todo = Todo(
            title=data.title,
            description=data.description,
            user_id=user_id,
        )
        saved_todo = await self._todo_repository.save(todo)
        return TodoResponse.model_validate(saved_todo)

    async def update_todo(
        self, todo_id: int, data: TodoUpdate, user_id: int
    ) -> TodoResponse:
        todo = await self._get_user_todo(todo_id, user_id)

        if data.title is not None:
            todo.title = data.title
        if data.description is not None:
            todo.description = data.description
        if data.completed is not None:
            todo.completed = data.completed

        todo.updated_at = datetime.utcnow()
        updated_todo = await self._todo_repository.update(todo)
        return TodoResponse.model_validate(updated_todo)

    async def delete_todo(self, todo_id: int, user_id: int) -> None:
        await self._get_user_todo(todo_id, user_id)
        await self._todo_repository.delete(todo_id)

    async def _get_user_todo(self, todo_id: int, user_id: int) -> Todo:
        todo = await self._todo_repository.find_by_id(todo_id)
        if todo is None or todo.user_id != user_id:
            raise EntityNotFoundError("Todo", todo_id)
        return todo
