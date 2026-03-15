from sqlalchemy.exc import IntegrityError

from app.db.repositories.base_repository import BaseRepository
from app.utils.exceptions import DBHTTPException
from app.utils.logger import logger
from quizy_shared.models import Question


class QuestionRepository(BaseRepository):
    model = Question

    async def create_one(self, data: dict) -> Question:
        try:
            question = await super().create(**data)
            await self.session.commit()
            return question
        except IntegrityError as e:
            logger.error(e)
            raise DBHTTPException(message="Question already exists")
        except Exception as e:
            logger.error(e)
            raise DBHTTPException(message="Question creation failed")

    async def get_many_by_quiz_id(
        self,
        quiz_id: str,
        page: int = 1,
        page_size: int = 10,
    ) -> tuple[list[Question], int]:
        questions, total = await super().get_many(
            page=page,
            page_size=page_size,
            quiz_id=quiz_id,
        )
        return questions or [], total or 0
