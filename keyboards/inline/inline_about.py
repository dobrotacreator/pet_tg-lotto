from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

ikb_about_text = {
    'about': '📖 Условия',
}

ikb_about = InlineKeyboardMarkup(row_width=2,
                                 inline_keyboard=[
                                     [
                                         InlineKeyboardButton(text=ikb_about_text['about'],
                                                              callback_data=ikb_about_text['about']),
                                     ]
                                 ])
