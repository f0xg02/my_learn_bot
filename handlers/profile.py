from aiogram import Router, types, F
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from middlewares.session import UserRepo

router = Router()

@router.callback_query(F.data == "profile")
async def catalog(callback: types.CallbackQuery, user_repo: UserRepo):
    user_balance = await user_repo.get_balance_by_tg_id(callback.from_user.id)
    user_buyed = await user_repo.get_cnt_by_tg_id(callback.from_user.id)
    await callback.message.edit_text(
        f"Ваше имя: {callback.from_user.first_name}\n\nБаланс: {user_balance}\nКуплено предметов: {user_buyed}",
        reply_markup=InlineKeyboardMarkup(inline_keyboard=[
            [InlineKeyboardButton(text="Назад", callback_data="before")]
        ])
    )