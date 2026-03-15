from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import Answer
from app.db.repositories.answer_repository import AnswerRepository


class AnswerService:
    def __init__(self, session: AsyncSession):
        self.answer_repository = AnswerRepository(session=session, model=Answer)

    async def create(self, data: dict) -> Answer:
        return await self.answer_repository.create_one(data=data)

    async def get_one(self, answer_id: str) -> Answer | None:
        return await self.answer_repository.get_one(id=answer_id)

    async def update_one(self, answer_id: str, data: dict) -> Answer | None:
        return await self.answer_repository.update_one(model_id=answer_id, data=data)

    async def delete_one(self, answer_id: str) -> Answer | None:
        return await self.answer_repository.delete_one(model_id=answer_id)

    async def get_many_by_question_id(
        self,
        question_id: int,
        page: int = 1,
        page_size: int = 10,
    ) -> tuple[list[Answer], int]:
        return await self.answer_repository.get_many_by_question_id(
            question_id=question_id,
            page=page,
            page_size=page_size,
        )
