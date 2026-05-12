from aiogram import Router, types, F
from keyboards.catalog_menu import catalog_kb
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from middlewares.session import CategoryRepo

router = Router()

@router.callback_query(F.data == "catalog")
async def catalog(callback: types.CallbackQuery, category_repo: CategoryRepo):
    categories = await category_repo.get_list()

    await callback.message.edit_text(
        "Каталог:",
        reply_markup=catalog_kb(categories)
    )

@router.callback_query(F.data == "before")
async def before(callback: types.CallbackQuery):
    await callback.message.edit_text(
        f"Привет {callback.from_user.first_name}.\n\nЯ бот для покупки доната в дота2.",
        reply_markup=InlineKeyboardMarkup(
        inline_keyboard=[
            [InlineKeyboardButton(text="Каталог", callback_data="catalog"), 
             InlineKeyboardButton(text="Профиль", callback_data="profile")],
            [InlineKeyboardButton(text="Пополнить баланс", callback_data="deposit")]
        ]
    )
    )