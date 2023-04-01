from aiogram.dispatcher.filters.state import StatesGroup, State


class Payment(StatesGroup):
    qiwi = State()
    yoomoney = State()
    cm = State()
