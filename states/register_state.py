from aiogram.filters.state import State, StatesGroup

class RegisterState(StatesGroup):
    name = State()
    surname = State()
    phone = State()
    interest = State()


