from datetime import timedelta

from src.application.schemas.auth import TokenResponse, UserCreate, UserLogin, UserResponse
from src.config import settings
from src.domain.exceptions import AuthenticationError, DuplicateEntityError
from src.domain.models.user import User
from src.domain.repositories.user_repository import UserRepository
from src.infrastructure.security import (
    create_access_token,
    decode_access_token,
    hash_password,
    verify_password,
)


class AuthService:
    def __init__(self, user_repository: UserRepository) -> None:
        self._user_repository = user_repository

    async def register(self, data: UserCreate) -> UserResponse:
        existing = await self._user_repository.find_by_email(data.email)
        if existing:
            raise DuplicateEntityError("User", "email", data.email)

        user = User(
            email=data.email,
            hashed_password=hash_password(data.password),
            full_name=data.full_name,
        )
        saved_user = await self._user_repository.save(user)
        return UserResponse.model_validate(saved_user)

    async def login(self, data: UserLogin) -> TokenResponse:
        user = await self._user_repository.find_by_email(data.email)
        if not user or not verify_password(data.password, user.hashed_password):
            raise AuthenticationError("Invalid email or password")

        if not user.is_active:
            raise AuthenticationError("User account is inactive")

        access_token = create_access_token(
            data={"sub": user.email},
            expires_delta=timedelta(minutes=settings.access_token_expire_minutes),
        )
        return TokenResponse(access_token=access_token)

    async def get_current_user(self, token: str) -> UserResponse:
        payload = decode_access_token(token)
        if payload is None:
            raise AuthenticationError("Invalid or expired token")

        email: str | None = payload.get("sub")
        if email is None:
            raise AuthenticationError("Invalid token payload")

        user = await self._user_repository.find_by_email(email)
        if user is None:
            raise AuthenticationError("User not found")

        if not user.is_active:
            raise AuthenticationError("User account is inactive")

        return UserResponse.model_validate(user)
