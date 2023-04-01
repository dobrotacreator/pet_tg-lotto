from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

ikb_back_text = {
    'back': '◀️ Назад',
}

ikb_back_button = InlineKeyboardButton(text=ikb_back_text['back'], callback_data=ikb_back_text['back'])
ikb_back = InlineKeyboardMarkup(row_width=1,
                                inline_keyboard=[
                                    [
                                        ikb_back_button
                                     ]
                                ])
