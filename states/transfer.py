from aiogram.dispatcher.filters.state import StatesGroup, State


class Transfer(StatesGroup):
    id = State()
    amount = State()
