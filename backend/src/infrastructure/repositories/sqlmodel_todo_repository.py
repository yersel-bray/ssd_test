from sqlmodel import select
from sqlmodel.ext.asyncio.session import AsyncSession

from src.domain.models.todo import Todo


class SQLModelTodoRepository:
    def __init__(self, session: AsyncSession) -> None:
        self._session = session

    async def find_by_id(self, todo_id: int) -> Todo | None:
        return await self._session.get(Todo, todo_id)

    async def find_by_user_id(self, user_id: int) -> list[Todo]:
        statement = select(Todo).where(Todo.user_id == user_id)
        result = await self._session.exec(statement)
        return list(result.all())

    async def save(self, todo: Todo) -> Todo:
        self._session.add(todo)
        await self._session.commit()
        await self._session.refresh(todo)
        return todo

    async def update(self, todo: Todo) -> Todo:
        self._session.add(todo)
        await self._session.commit()
        await self._session.refresh(todo)
        return todo

    async def delete(self, todo_id: int) -> None:
        todo = await self._session.get(Todo, todo_id)
        if todo:
            await self._session.delete(todo)
            await self._session.commit()
