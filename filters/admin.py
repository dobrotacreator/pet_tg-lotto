from aiogram import types
from aiogram.dispatcher.filters import BoundFilter
from aiogram.types import CallbackQuery

from data import config


class IsAdmin(BoundFilter):
    async def check(self, msg: [types.Message, CallbackQuery]):
        return msg.from_user.id in config.admins_ids
