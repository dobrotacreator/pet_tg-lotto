from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from data import config

ikb_support_text = {
    'write': '📩 Написать',
    'faq': '❔ FAQ',
}

ikb_support = InlineKeyboardMarkup(row_width=2,
                                   inline_keyboard=[
                                       [
                                           InlineKeyboardButton(text=ikb_support_text['write'],
                                                                url=config.support_url[0]),
                                           InlineKeyboardButton(text=ikb_support_text['faq'],
                                                                callback_data=ikb_support_text['faq']),
                                       ]
                                   ])
