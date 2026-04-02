from datetime import timedelta

from sqlalchemy import select, update, delete, func
from sqlalchemy.ext.asyncio import AsyncSession

from bot.db.models import User


class UsersRepository:
    def __init__(self, session: AsyncSession):
        self.session = session

    async def upsert_active(self, user_id: int) -> None:
        res = await self.session.execute(select(User).where(User.user_id == user_id))
        user = res.scalar_one_or_none()
        if user is None:
            self.session.add(User(user_id=user_id, active=True))
        else:
            user.active = True
        await self.session.commit()

    async def set_active(self, user_id: int, active: bool) -> None:
        await self.session.execute(
            update(User)
            .where(User.user_id == user_id)
            .values(active=active)
        )
        await self.session.commit()

    async def count_active(self) -> int:
        res = await self.session.execute(
            select(func.count()).select_from(User).where(User.active.is_(True))
        )
        return int(res.scalar_one())

    async def get_all_users(self) -> list[User]:
        res = await self.session.execute(select(User))
        return list(res.scalars().all())

    async def delete_inactive_older_than_days(self, days: int) -> int:
        """
        Del inactive users older than days
        """
        threshold = func.now() - timedelta(days=days)
        res = await self.session.execute(
            delete(User).where(
                User.active.is_(False),
                User.last_update_date < threshold,
            )
        )
        await self.session.commit()
        return int(res.rowcount or 0)