import asyncio
import logging

from bot.config import load_config
from bot.loader import create_bot_and_dispatcher
from bot.db.base import create_engine, create_sessionmaker, Base
from bot.middlewares.db import DbSessionMiddleware
from bot.handlers import get_routers
from bot.services.cleanup import cleanup_loop

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)


async def main():
    config = load_config()
    bot, dp = create_bot_and_dispatcher(config)

    engine = create_engine(config.pg_dsn)

    sessionmaker = create_sessionmaker(engine)

    dp.update.middleware(DbSessionMiddleware(sessionmaker, config))

    for r in get_routers():
        dp.include_router(r)

    # background cleanup
    asyncio.create_task(
        cleanup_loop(
            sessionmaker=sessionmaker,
            days=config.cleanup_days,
            interval=config.cleanup_interval,
        )
    )

    logger.info("Bot started")
    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())