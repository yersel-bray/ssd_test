from unittest.mock import AsyncMock

import pytest

from src.application.schemas.auth import UserCreate, UserLogin
from src.application.services.auth_service import AuthService
from src.domain.exceptions import AuthenticationError, DuplicateEntityError
from src.domain.models.user import User
from src.infrastructure.security import hash_password


@pytest.fixture
def mock_repo() -> AsyncMock:
    return AsyncMock()


@pytest.fixture
def auth_service(mock_repo: AsyncMock) -> AuthService:
    return AuthService(mock_repo)


class TestAuthServiceRegister:
    async def test_should_register_new_user(
        self, auth_service: AuthService, mock_repo: AsyncMock
    ) -> None:
        mock_repo.find_by_email.return_value = None
        mock_repo.save.return_value = User(
            id=1,
            email="test@example.com",
            hashed_password="hashed",
            full_name="Test User",
        )

        result = await auth_service.register(
            UserCreate(email="test@example.com", password="securepass123", full_name="Test User")
        )

        assert result.email == "test@example.com"
        assert result.full_name == "Test User"
        assert result.id == 1
        mock_repo.save.assert_called_once()

    async def test_should_raise_when_email_already_exists(
        self, auth_service: AuthService, mock_repo: AsyncMock
    ) -> None:
        mock_repo.find_by_email.return_value = User(
            id=1,
            email="test@example.com",
            hashed_password="hashed",
            full_name="Existing User",
        )

        with pytest.raises(DuplicateEntityError):
            await auth_service.register(
                UserCreate(
                    email="test@example.com", password="securepass123", full_name="Test User"
                )
            )


class TestAuthServiceLogin:
    async def test_should_return_token_for_valid_credentials(
        self, auth_service: AuthService, mock_repo: AsyncMock
    ) -> None:
        hashed = hash_password("securepass123")
        mock_repo.find_by_email.return_value = User(
            id=1,
            email="test@example.com",
            hashed_password=hashed,
            full_name="Test User",
        )

        result = await auth_service.login(
            UserLogin(email="test@example.com", password="securepass123")
        )

        assert result.access_token is not None
        assert result.token_type == "bearer"

    async def test_should_raise_for_wrong_password(
        self, auth_service: AuthService, mock_repo: AsyncMock
    ) -> None:
        hashed = hash_password("correct_password")
        mock_repo.find_by_email.return_value = User(
            id=1,
            email="test@example.com",
            hashed_password=hashed,
            full_name="Test User",
        )

        with pytest.raises(AuthenticationError):
            await auth_service.login(
                UserLogin(email="test@example.com", password="wrong_password")
            )

    async def test_should_raise_for_nonexistent_user(
        self, auth_service: AuthService, mock_repo: AsyncMock
    ) -> None:
        mock_repo.find_by_email.return_value = None

        with pytest.raises(AuthenticationError):
            await auth_service.login(
                UserLogin(email="nobody@example.com", password="securepass123")
            )

    async def test_should_raise_for_inactive_user(
        self, auth_service: AuthService, mock_repo: AsyncMock
    ) -> None:
        hashed = hash_password("securepass123")
        mock_repo.find_by_email.return_value = User(
            id=1,
            email="test@example.com",
            hashed_password=hashed,
            full_name="Test User",
            is_active=False,
        )

        with pytest.raises(AuthenticationError):
            await auth_service.login(
                UserLogin(email="test@example.com", password="securepass123")
            )
