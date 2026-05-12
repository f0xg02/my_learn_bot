from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

def apply_or_cancel(add):
    return InlineKeyboardMarkup(inline_keyboard=[
        [InlineKeyboardButton(text="Да", callback_data=f"update:{add}")],
        [InlineKeyboardButton(text="Нет", callback_data="cancel")]
        ])