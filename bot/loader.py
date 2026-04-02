import redis.asyncio as redis
from aiogram import Bot, Dispatcher
from aiogram.fsm.storage.redis import RedisStorage

from bot.config import Config


def create_bot_and_dispatcher(config: Config) -> tuple[Bot, Dispatcher]:
    red = redis.from_url(config.redis_dsn)
    storage = RedisStorage(red)

    bot = Bot(token=config.bot_token)
    dp = Dispatcher(storage=storage)
    return bot, dp