from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from src.domain.models.user import User


class SQLModelUserRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def find_by_id(self, user_id: int) -> User | None:
        return await self._session.get(User, user_id)

    async def find_by_email(self, email: str) -> User | None:
        statement = select(User).where(User.email == email)
        result = await self._session.exec(statement)
        return result.first()

    async def save(self, user: User) -> User:
        self._session.add(user)
        await self._session.commit()
        await self._session.refresh(user)
        return user

    async def delete(self, user_id: int) -> None:
        user = await self._session.get(User, user_id)
        if user:
            await self._session.delete(user)
            await self._session.commit()
