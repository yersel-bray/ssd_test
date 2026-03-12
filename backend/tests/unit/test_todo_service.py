from datetime import datetime
from unittest.mock import AsyncMock

import pytest

from src.application.schemas.todo import TodoCreate, TodoUpdate
from src.application.services.todo_service import TodoService
from src.domain.exceptions import EntityNotFoundError
from src.domain.models.todo import Todo


@pytest.fixture
def mock_repo() -> AsyncMock:
    return AsyncMock()


@pytest.fixture
def todo_service(mock_repo: AsyncMock) -> TodoService:
    return TodoService(mock_repo)


class TestTodoServiceListTodos:
    async def test_should_return_user_todos(
        self, todo_service: TodoService, mock_repo: AsyncMock
    ) -> None:
        mock_repo.find_by_user_id.return_value = [
            Todo(id=1, title="Todo 1", user_id=1),
            Todo(id=2, title="Todo 2", user_id=1),
        ]

        result = await todo_service.list_todos(user_id=1)

        assert len(result) == 2
        assert result[0].title == "Todo 1"
        mock_repo.find_by_user_id.assert_called_once_with(1)

    async def test_should_return_empty_list_when_no_todos(
        self, todo_service: TodoService, mock_repo: AsyncMock
    ) -> None:
        mock_repo.find_by_user_id.return_value = []

        result = await todo_service.list_todos(user_id=1)

        assert result == []


class TestTodoServiceCreateTodo:
    async def test_should_create_todo(
        self, todo_service: TodoService, mock_repo: AsyncMock
    ) -> None:
        mock_repo.save.return_value = Todo(
            id=1, title="New todo", user_id=1
        )

        result = await todo_service.create_todo(
            TodoCreate(title="New todo"), user_id=1
        )

        assert result.title == "New todo"
        assert result.user_id == 1
        mock_repo.save.assert_called_once()


class TestTodoServiceGetTodo:
    async def test_should_return_todo_when_found(
        self, todo_service: TodoService, mock_repo: AsyncMock
    ) -> None:
        mock_repo.find_by_id.return_value = Todo(
            id=1, title="My todo", user_id=1
        )

        result = await todo_service.get_todo(todo_id=1, user_id=1)

        assert result.title == "My todo"

    async def test_should_raise_when_todo_not_found(
        self, todo_service: TodoService, mock_repo: AsyncMock
    ) -> None:
        mock_repo.find_by_id.return_value = None

        with pytest.raises(EntityNotFoundError):
            await todo_service.get_todo(todo_id=999, user_id=1)

    async def test_should_raise_when_todo_belongs_to_other_user(
        self, todo_service: TodoService, mock_repo: AsyncMock
    ) -> None:
        mock_repo.find_by_id.return_value = Todo(
            id=1, title="Other user todo", user_id=2
        )

        with pytest.raises(EntityNotFoundError):
            await todo_service.get_todo(todo_id=1, user_id=1)


class TestTodoServiceUpdateTodo:
    async def test_should_update_todo_title(
        self, todo_service: TodoService, mock_repo: AsyncMock
    ) -> None:
        existing = Todo(id=1, title="Old title", user_id=1)
        mock_repo.find_by_id.return_value = existing
        mock_repo.update.return_value = Todo(
            id=1, title="New title", user_id=1
        )

        result = await todo_service.update_todo(
            todo_id=1, data=TodoUpdate(title="New title"), user_id=1
        )

        assert result.title == "New title"

    async def test_should_toggle_completed(
        self, todo_service: TodoService, mock_repo: AsyncMock
    ) -> None:
        existing = Todo(id=1, title="Todo", user_id=1, completed=False)
        mock_repo.find_by_id.return_value = existing
        mock_repo.update.return_value = Todo(
            id=1, title="Todo", user_id=1, completed=True
        )

        result = await todo_service.update_todo(
            todo_id=1, data=TodoUpdate(completed=True), user_id=1
        )

        assert result.completed is True


class TestTodoServiceDeleteTodo:
    async def test_should_delete_todo(
        self, todo_service: TodoService, mock_repo: AsyncMock
    ) -> None:
        mock_repo.find_by_id.return_value = Todo(
            id=1, title="To delete", user_id=1
        )

        await todo_service.delete_todo(todo_id=1, user_id=1)

        mock_repo.delete.assert_called_once_with(1)

    async def test_should_raise_when_deleting_nonexistent_todo(
        self, todo_service: TodoService, mock_repo: AsyncMock
    ) -> None:
        mock_repo.find_by_id.return_value = None

        with pytest.raises(EntityNotFoundError):
            await todo_service.delete_todo(todo_id=999, user_id=1)
