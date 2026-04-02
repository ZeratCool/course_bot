import logging

from aiogram import Router
from aiogram.filters import Command
from aiogram.types import Message

from bot.config import Config
from bot.db.repo.users import UsersRepository

logger = logging.getLogger(__name__)
router = Router()

@router.message(Command("sendall"))
async def send_all(message: Message, config: Config, users_repo: UsersRepository):
    # only private
    if message.chat.type != "private":
        return
    # only admin
    if message.from_user.id != config.admin_id:
        return
    text = message.text.replace("/sendall", "", 1).strip()
    if not text:
        await message.answer("Текст пуст. Пример: /sendall Привет!")
        return
    users = await users_repo.get_all_users()
    active_before = await users_repo.count_active()
    ok = 0
    fail = 0
    for u in users:
        try:
            await message.bot.send_message(u.user_id, text)
            ok += 1
            if not u.active:
                await users_repo.set_active(u.user_id, True)
        except Exception:
            fail += 1
            logger.exception("Failed send to user_id=%s", u.user_id)
            await users_repo.set_active(u.user_id, False)

    await message.answer(
        f"Рассылка завершена.\n"
        f"Доставлено: {ok}\n"
        f"Ошибок: {fail}\n"
        f"Активных до рассылки: {active_before}"
    )