from httpx import AsyncClient


class TestHealthCheck:
    async def test_should_return_ok(self, client: AsyncClient) -> None:
        response = await client.get("/health")

        assert response.status_code == 200
        assert response.json() == {"status": "ok"}
