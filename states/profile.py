from aiogram.fsm.state import StatesGroup, State

class UserDepositState(StatesGroup):
    INPUT_ADD = State()
    APPLY_DEPOSIT = State()

    