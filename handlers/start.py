from aiogram import Router, types
from aiogram.filters import Command
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from repositories.user import UserRepo

router = Router()

@router.message(Command("start"))
async def start(message:types.Message, user_repo: UserRepo):
    await user_repo.create_user_n(message.from_user.id, 0, 0)
    await message.answer(
        f"Привет {message.from_user.first_name}.\n\nЯ бот для покупки доната в игре Дота2.",
        reply_markup=
        InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Каталог", callback_data="catalog"), 
             InlineKeyboardButton(text="Профиль", callback_data="profile")],
            [InlineKeyboardButton(text="Пополнить баланс", callback_data="deposit")]
        ]
    )
    )