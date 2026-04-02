from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton


def next_button(step: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Далее", callback_data=f"continue_{step}")]
        ]
    )