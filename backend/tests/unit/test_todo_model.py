from datetime import datetime

from src.domain.models.todo import Todo


class TestTodoModel:
    def test_should_create_todo_with_required_fields(self) -> None:
        todo = Todo(title="Buy groceries", user_id=1)

        assert todo.title == "Buy groceries"
        assert todo.user_id == 1
        assert todo.description is None
        assert todo.completed is False
        assert todo.id is None

    def test_should_have_timestamps(self) -> None:
        todo = Todo(title="Buy groceries", user_id=1)

        assert isinstance(todo.created_at, datetime)
        assert isinstance(todo.updated_at, datetime)

    def test_should_accept_optional_description(self) -> None:
        todo = Todo(title="Buy groceries", user_id=1, description="Milk, eggs, bread")

        assert todo.description == "Milk, eggs, bread"
