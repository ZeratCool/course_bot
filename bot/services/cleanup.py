import asyncio
import logging

from sqlalchemy.ext.asyncio import async_sessionmaker, AsyncSession

from bot.db.repo.users import UsersRepository

logger = logging.getLogger(__name__)


async def cleanup_loop(
        sessionmaker: async_sessionmaker[AsyncSession],
        days: int,
        interval: int
):
    while True:
        try:
            async with sessionmaker() as session:
                rep = UsersRepository(session)
                deleted = await rep.delete_inactive_older_than_days(days)
                if deleted:
                    logger.info(f"Cleanup: deleted {deleted} inactive older than {days} days")
        except Exception as e:
            logger.exception(f"Cleanup: exception occurred\nVVVVVVVVVVVVV\n{e}")

        await asyncio.sleep(interval)
