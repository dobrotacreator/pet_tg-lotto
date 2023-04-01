from aiogram import types
from aiogram.dispatcher.filters import BoundFilter
from keyboards.inline import ikb_start
from loader import bot


class IsSubscriber(BoundFilter):
    async def check(self, msg: types.Message):
        sub = await bot.get_chat_member(chat_id="@", user_id=msg.from_user.id)
        if sub.status != types.ChatMemberStatus.LEFT:
            return True
        else:
            await bot.send_message(
                msg.from_user.id,
                "Для продолжения подпишись на канал 👇",
                reply_markup=ikb_start,
            )
            return False
