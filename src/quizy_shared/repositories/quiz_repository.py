from sqlalchemy.exc import IntegrityError

from app.db.repositories.base_repository import BaseRepository
from app.utils.exceptions import DBHTTPException
from app.utils.logger import logger
from quizy_shared.models import Quiz


class QuizRepository(BaseRepository):
    model = Quiz

    async def create_one(self, data: dict) -> Quiz:
        try:
            quiz = await super().create(**data)
            await self.session.commit()
            return quiz
        except IntegrityError as e:
            logger.error(e)
            raise DBHTTPException(message="Quiz already exists")
        except Exception as e:
            logger.error(e)
            raise DBHTTPException(message="Quiz creation failed")

    async def get_many_by_creator_id(
        self,
        creator_id: str,
        page: int = 1,
        page_size: int = 10,
    ) -> tuple[list[Quiz], int]:
        quizzes, total = await super().get_many(
            page=page,
            page_size=page_size,
            creator_id=creator_id,
        )
        return quizzes or [], total or 0
