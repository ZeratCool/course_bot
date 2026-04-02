from aiogram import Router, F
from aiogram.types import CallbackQuery, FSInputFile

from bot.keyboards.inline import next_button
from bot.media.content import (
    FLOW_MESSAGES,
    media_path_2, media_path_3,
    video_path_1, video_path_2,
)

router = Router()
FLOW_STEPS = [
    {"type": "video", "path": video_path_1, "text": FLOW_MESSAGES[0]},
    {"type": "video", "path": video_path_2, "text": FLOW_MESSAGES[1]},
    {"type": "photo", "path": media_path_2, "text": FLOW_MESSAGES[2]},
    {"type": "text", "text": FLOW_MESSAGES[3]},
    {"type": "photo", "path": media_path_3, "text": FLOW_MESSAGES[4]},
]

@router.callback_query(F.data.startswith("continue_"))
async def process_continue(cb: CallbackQuery):
    if not cb.data:
        return

    step = int(cb.data.split("_")[1])

    if step >= len(FLOW_STEPS):
        await cb.answer()
        return

    step_data = FLOW_STEPS[step]
    text = step_data.get("text", "")
    markup = next_button(step + 1) if step + 1 < len(FLOW_STEPS) else None

    if step_data["type"] == "photo":
        await cb.message.answer_photo(
            photo=FSInputFile(step_data["path"]),
            caption=text,
            reply_markup=markup
        )
    elif step_data["type"] == "video":
        await cb.message.answer_video(
            video=FSInputFile(step_data["path"]),
            caption=text,
            reply_markup=markup
        )
    elif step_data["type"] == "text":
        await cb.message.answer(
            text=text,
            reply_markup=markup
        )

    await cb.answer()