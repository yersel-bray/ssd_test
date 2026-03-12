from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlmodel.ext.asyncio.session import AsyncSession

from src.application.schemas.auth import UserResponse
from src.application.services.auth_service import AuthService
from src.application.services.todo_service import TodoService
from src.domain.exceptions import AuthenticationError
from src.infrastructure.database import get_session
from src.infrastructure.repositories.sqlmodel_todo_repository import SQLModelTodoRepository
from src.infrastructure.repositories.sqlmodel_user_repository import SQLModelUserRepository

security_scheme = HTTPBearer()


async def get_auth_service(
    session: AsyncSession = Depends(get_session),
) -> AuthService:
    repository = SQLModelUserRepository(session)
    return AuthService(repository)


async def get_current_user(
    credentials: HTTPAuthorizationCredentials = Depends(security_scheme),
    auth_service: AuthService = Depends(get_auth_service),
) -> UserResponse:
    try:
        return await auth_service.get_current_user(credentials.credentials)
    except AuthenticationError as exc:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail=str(exc),
            headers={"WWW-Authenticate": "Bearer"},
        ) from exc


async def get_todo_service(
    session: AsyncSession = Depends(get_session),
) -> TodoService:
    repository = SQLModelTodoRepository(session)
    return TodoService(repository)
