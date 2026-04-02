from aiogram import Router
from aiogram.filters import CommandStart
from aiogram.types import Message, FSInputFile

from bot.db.repo.users import UsersRepository
from bot.keyboards.inline import next_button
from bot.media.content import media_path_1, Bottons

router = Router()


@router.message(CommandStart())
async def cmd_start(message: Message, users_repo: UsersRepository):
    await users_repo.upsert_active(message.from_user.id)

    photo = FSInputFile(media_path_1)
    await message.answer_photo(
        photo=photo,
        caption=Bottons.button_0_photo,
        reply_markup=next_button(0),
    )