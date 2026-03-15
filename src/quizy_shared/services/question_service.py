from sqlalchemy.ext.asyncio import AsyncSession

from app.db.models import Question
from app.db.repositories.question_repository import QuestionRepository


class QuestionService:
    def __init__(self, session: AsyncSession):
        self.question_repository = QuestionRepository(session=session, model=Question)

    async def create(self, data: dict) -> Question:
        return await self.question_repository.create_one(data=data)

    async def get_one(self, question_id: int) -> Question | None:
        return await self.question_repository.get_one(id=question_id)

    async def update_one(self, question_id: int, data: dict) -> Question | None:
        return await self.question_repository.update_one(model_id=question_id, data=data)

    async def delete_one(self, question_id: int) -> Question | None:
        return await self.question_repository.delete_one(model_id=question_id)

    async def get_many_by_quiz_id(
        self,
        quiz_id: str,
        page: int = 1,
        page_size: int = 10,
    ) -> tuple[list[Question], int]:
        return await self.question_repository.get_many_by_quiz_id(
            quiz_id=quiz_id,
            page=page,
            page_size=page_size,
        )
