import logging
from aiogram import Dispatcher
from data.config import logging_ids


async def on_startup_notify(dp: Dispatcher):
    for log_id in logging_ids:
        try:
            text = 'Bot running'
            await dp.bot.send_message(chat_id=log_id, text=text)
        except Exception as err:
            logging.exception(err)
