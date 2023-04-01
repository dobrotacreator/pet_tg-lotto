from aiogram.dispatcher.filters.state import StatesGroup, State


class TopUp(StatesGroup):
    id = State()
    text = State()
    amount = State()