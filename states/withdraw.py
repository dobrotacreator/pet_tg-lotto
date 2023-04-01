from aiogram.dispatcher.filters.state import StatesGroup, State


class Withdraw(StatesGroup):
    amount = State()
    address = State()
