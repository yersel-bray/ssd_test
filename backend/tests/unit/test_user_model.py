from datetime import datetime

from src.domain.models.user import User


class TestUserModel:
    def test_should_create_user_with_required_fields(self) -> None:
        user = User(
            email="test@example.com",
            hashed_password="hashed123",
            full_name="Test User",
        )

        assert user.email == "test@example.com"
        assert user.hashed_password == "hashed123"
        assert user.full_name == "Test User"
        assert user.is_active is True
        assert user.id is None

    def test_should_have_created_at_default(self) -> None:
        user = User(
            email="test@example.com",
            hashed_password="hashed123",
            full_name="Test User",
        )

        assert isinstance(user.created_at, datetime)

    def test_should_default_is_active_to_true(self) -> None:
        user = User(
            email="test@example.com",
            hashed_password="hashed123",
            full_name="Test User",
        )

        assert user.is_active is True
