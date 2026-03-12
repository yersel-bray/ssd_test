import pytest
from httpx import AsyncClient


@pytest.fixture
async def auth_headers(client: AsyncClient) -> dict[str, str]:
    await client.post(
        "/api/v1/auth/register",
        json={
            "email": "test@example.com",
            "password": "securepass123",
            "full_name": "Test User",
        },
    )
    login_response = await client.post(
        "/api/v1/auth/login",
        json={"email": "test@example.com", "password": "securepass123"},
    )
    token = login_response.json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


class TestTodoCreate:
    async def test_should_create_todo(
        self, client: AsyncClient, auth_headers: dict[str, str]
    ) -> None:
        response = await client.post(
            "/api/v1/todos/",
            json={"title": "Buy groceries"},
            headers=auth_headers,
        )

        assert response.status_code == 201
        data = response.json()
        assert data["title"] == "Buy groceries"
        assert data["completed"] is False
        assert "id" in data

    async def test_should_create_todo_with_description(
        self, client: AsyncClient, auth_headers: dict[str, str]
    ) -> None:
        response = await client.post(
            "/api/v1/todos/",
            json={"title": "Buy groceries", "description": "Milk and eggs"},
            headers=auth_headers,
        )

        assert response.status_code == 201
        assert response.json()["description"] == "Milk and eggs"

    async def test_should_reject_empty_title(
        self, client: AsyncClient, auth_headers: dict[str, str]
    ) -> None:
        response = await client.post(
            "/api/v1/todos/",
            json={"title": ""},
            headers=auth_headers,
        )

        assert response.status_code == 422

    async def test_should_reject_unauthenticated(self, client: AsyncClient) -> None:
        response = await client.post(
            "/api/v1/todos/",
            json={"title": "Buy groceries"},
        )

        assert response.status_code in (401, 403)


class TestTodoList:
    async def test_should_list_user_todos(
        self, client: AsyncClient, auth_headers: dict[str, str]
    ) -> None:
        await client.post(
            "/api/v1/todos/",
            json={"title": "Todo 1"},
            headers=auth_headers,
        )
        await client.post(
            "/api/v1/todos/",
            json={"title": "Todo 2"},
            headers=auth_headers,
        )

        response = await client.get("/api/v1/todos/", headers=auth_headers)

        assert response.status_code == 200
        assert len(response.json()) == 2

    async def test_should_return_empty_list_when_no_todos(
        self, client: AsyncClient, auth_headers: dict[str, str]
    ) -> None:
        response = await client.get("/api/v1/todos/", headers=auth_headers)

        assert response.status_code == 200
        assert response.json() == []


class TestTodoGet:
    async def test_should_get_todo_by_id(
        self, client: AsyncClient, auth_headers: dict[str, str]
    ) -> None:
        create_response = await client.post(
            "/api/v1/todos/",
            json={"title": "My todo"},
            headers=auth_headers,
        )
        todo_id = create_response.json()["id"]

        response = await client.get(
            f"/api/v1/todos/{todo_id}", headers=auth_headers
        )

        assert response.status_code == 200
        assert response.json()["title"] == "My todo"

    async def test_should_return_404_for_nonexistent_todo(
        self, client: AsyncClient, auth_headers: dict[str, str]
    ) -> None:
        response = await client.get("/api/v1/todos/999", headers=auth_headers)

        assert response.status_code == 404


class TestTodoUpdate:
    async def test_should_update_todo_title(
        self, client: AsyncClient, auth_headers: dict[str, str]
    ) -> None:
        create_response = await client.post(
            "/api/v1/todos/",
            json={"title": "Old title"},
            headers=auth_headers,
        )
        todo_id = create_response.json()["id"]

        response = await client.put(
            f"/api/v1/todos/{todo_id}",
            json={"title": "New title"},
            headers=auth_headers,
        )

        assert response.status_code == 200
        assert response.json()["title"] == "New title"

    async def test_should_toggle_completed(
        self, client: AsyncClient, auth_headers: dict[str, str]
    ) -> None:
        create_response = await client.post(
            "/api/v1/todos/",
            json={"title": "My todo"},
            headers=auth_headers,
        )
        todo_id = create_response.json()["id"]

        response = await client.put(
            f"/api/v1/todos/{todo_id}",
            json={"completed": True},
            headers=auth_headers,
        )

        assert response.status_code == 200
        assert response.json()["completed"] is True


class TestTodoDelete:
    async def test_should_delete_todo(
        self, client: AsyncClient, auth_headers: dict[str, str]
    ) -> None:
        create_response = await client.post(
            "/api/v1/todos/",
            json={"title": "To delete"},
            headers=auth_headers,
        )
        todo_id = create_response.json()["id"]

        response = await client.delete(
            f"/api/v1/todos/{todo_id}", headers=auth_headers
        )

        assert response.status_code == 204

        get_response = await client.get(
            f"/api/v1/todos/{todo_id}", headers=auth_headers
        )
        assert get_response.status_code == 404

    async def test_should_return_404_for_nonexistent_todo(
        self, client: AsyncClient, auth_headers: dict[str, str]
    ) -> None:
        response = await client.delete("/api/v1/todos/999", headers=auth_headers)

        assert response.status_code == 404
