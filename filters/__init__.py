from aiogram import Dispatcher
from .admin import IsAdmin
from .chat_subscriber import IsSubscriber


async def setup(dp: Dispatcher):
    dp.filters_factory.bind(IsAdmin)
    dp.filters_factory.bind(IsSubscriber)
