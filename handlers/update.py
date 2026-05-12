from aiogram import Router, types, F
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup

from repositories.user import UserRepo
from repositories.categories import CategoryRepo

router = Router()

@router.callback_query(F.data.startswith("update"))
async def update_money(callback: types.CallbackQuery, user_repo: UserRepo):
    try:
        add = int(callback.data.split(":")[1])
        await user_repo.update_money_by_tg_id(callback.from_user.id, add)
        await callback.message.edit_text(f"Успешно",
                                         reply_markup=InlineKeyboardMarkup(inline_keyboard=
                                                               [[InlineKeyboardButton(text="Назад", callback_data="deposit")]]))
    except OverflowError:
        await callback.message.edit_text(f"Слишком большое число",
                                         reply_markup=InlineKeyboardMarkup(inline_keyboard=
                                                               [[InlineKeyboardButton(text="Назад", callback_data="deposit")]]))

@router.callback_query(F.data.startswith("no"))
async def you_sure(callback: types.CallbackQuery, category_repo: CategoryRepo):
    price = await category_repo.get_price_by_book_id(callback.data.split(":")[1])
    item_name = await category_repo.get_item_name_by_book_id(callback.data.split(":")[1])
    description = await category_repo.get_description_by_book_id(callback.data.split(":")[1])
    keyboard = [
        [InlineKeyboardButton(text="Да", callback_data=f"buy:{callback.data.split(':')[1]}")],
        [InlineKeyboardButton(text="Назад", callback_data="catalog")]
    ]
    await callback.message.edit_text(
        f"Хотите ли вы приобрести {item_name}?\n\nЦена: {price}\nОписание: {description}",
        reply_markup=InlineKeyboardMarkup(inline_keyboard=keyboard)
    )

@router.callback_query(F.data.startswith("buy"))
async def update_money(callback: types.CallbackQuery, category_repo: CategoryRepo, user_repo: UserRepo):
    price_user = await user_repo.get_balance_by_tg_id(callback.from_user.id)
    price_item = await category_repo.get_price_by_book_id(callback.data.split(":")[1])
    if price_user >= price_item:
        await user_repo.update_money_by_tg_id(callback.from_user.id, -price_item)
        await user_repo.update_cnt_by_tg_id(callback.from_user.id, 1)
        await callback.message.edit_text("Успешно куплено",
            reply_markup=InlineKeyboardMarkup(inline_keyboard=[
                [InlineKeyboardButton(text="Назад", callback_data="before")]
            ]))
    else:
        await callback.message.edit_text(f"Вам не хватает {price_item - price_user} монет\nПополнить их вы можете в нашем магазине",
            reply_markup=InlineKeyboardMarkup(inline_keyboard=[
                [InlineKeyboardButton(text="Назад", callback_data="before")]
            ]))
