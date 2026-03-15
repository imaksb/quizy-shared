from sqlalchemy.exc import IntegrityError

from app.db.repositories.base_repository import BaseRepository
from app.utils.exceptions import DBHTTPException
from app.utils.logger import logger
from quizy_shared.models import Answer


class AnswerRepository(BaseRepository):
    model = Answer

    async def create_one(self, data: dict) -> Answer:
        try:
            answer = await super().create(**data)
            await self.session.commit()
            return answer
        except IntegrityError as e:
            logger.error(e)
            raise DBHTTPException(message="Answer already exists")
        except Exception as e:
            logger.error(e)
            raise DBHTTPException(message="Answer creation failed")

    async def get_many_by_question_id(
        self,
        question_id: int,
        page: int = 1,
        page_size: int = 10,
    ) -> tuple[list[Answer], int]:
        answers, total = await super().get_many(
            page=page,
            page_size=page_size,
            question_id=question_id,
        )
        return answers or [], total or 0
