from aiogram import Router, types, F
from aiogram.fsm.context import FSMContext
from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup
from keyboards.applyorcancel import apply_or_cancel

from repositories.user import UserRepo
from states.profile import UserDepositState

router = Router()

@router.callback_query(F.data == "FsmUpdate")
async def FsmUpdate(callback_query: types.callback_query, state: FSMContext):
    await callback_query.message.edit_text(text="Введите сумму пополнения", 
                                           reply_markup=InlineKeyboardMarkup(inline_keyboard=[[InlineKeyboardButton(text="Назад", callback_data="cancel")]]))
    await state.set_state(UserDepositState.INPUT_ADD)

@router.callback_query(F.data == "cancel")
@router.callback_query(F.data == "deposit")
async def user_cancel(callback_query :types.callback_query, state: FSMContext):
    if F.data == "cancel":
        await state.clear()
    await callback_query.message.edit_text(
        text="Пополнить баланс:",
        reply_markup=InlineKeyboardMarkup(inline_keyboard=
            [
            [InlineKeyboardButton(text="100", callback_data="update:100"), 
             InlineKeyboardButton(text="500", callback_data="update:500")],
            [InlineKeyboardButton(text="1000", callback_data="update:1000")],
            [InlineKeyboardButton(text="Ввести свое число", callback_data="FsmUpdate"),
             InlineKeyboardButton(text="Назад", callback_data="before")]])
    )

@router.message(UserDepositState.INPUT_ADD)
async def user_add(message: types.Message, state: FSMContext, user_repo: UserRepo):
    input_text = message.text
    if not input_text.isdigit():
        await message.answer(text="Введите положительное число", 
                             reply_markup=InlineKeyboardMarkup(inline_keyboard=
                                                               [[InlineKeyboardButton(text="Назад", callback_data="deposit")]]))
        return
    if int(input_text) < 0:
        await message.answer(text="Введите положительное число", 
                             reply_markup=InlineKeyboardMarkup(inline_keyboard=
                                                               [[InlineKeyboardButton(text="Назад", callback_data="deposit")]]))
        return
    await state.set_data({"add": int(input_text)})
    await message.answer(
        text=f"Подтверждаете пополнение баланса на {input_text} рублей?",
        reply_markup=apply_or_cancel(int(input_text))
    )
    #balance_user = UserRepo.get_balance_by_tg_id(message.from_user.id)