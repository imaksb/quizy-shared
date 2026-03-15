from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import Quiz
from app.db.repositories.quiz_repository import QuizRepository


class QuizService:
    def __init__(self, session: AsyncSession):
        self.quiz_repository = QuizRepository(session=session, model=Quiz)

    async def create(self, data: dict) -> Quiz:
        return await self.quiz_repository.create_one(data=data)

    async def get_one(self, quiz_id: str) -> Quiz | None:
        return await self.quiz_repository.get_one(id=quiz_id)

    async def update_one(self, quiz_id: str, data: dict) -> Quiz | None:
        return await self.quiz_repository.update_one(model_id=quiz_id, data=data)

    async def delete_one(self, quiz_id: str) -> Quiz | None:
        return await self.quiz_repository.delete_one(model_id=quiz_id)

    async def get_many_by_creator_id(
        self,
        creator_id: str,
        page: int = 1,
        page_size: int = 10,
    ) -> tuple[list[Quiz], int]:
        return await self.quiz_repository.get_many_by_creator_id(
            creator_id=creator_id,
            page=page,
            page_size=page_size,
        )
