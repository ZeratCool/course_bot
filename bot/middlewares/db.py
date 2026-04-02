from aiogram import BaseMiddleware
from aiogram.types import TelegramObject
from sqlalchemy.ext.asyncio import AsyncSession, async_sessionmaker

from bot.config import Config
from bot.db.repo.users import UsersRepository


class DbSessionMiddleware(BaseMiddleware):
    def __init__(self, sessionmaker: async_sessionmaker[AsyncSession], config: Config):
        self.sessionmaker = sessionmaker
        self.config = config

    async def __call__(self, handler, event: TelegramObject, data: dict):
        async with self.sessionmaker() as session:
            data["config"] = self.config
            data["session"] = session
            data["users_repo"] = UsersRepository(session)
            return await handler(event, data)