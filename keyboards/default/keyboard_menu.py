from aiogram.types import ReplyKeyboardMarkup, KeyboardButton

kb_menu_text = {
    'lottery': '🎟 Лотерея',
    'personal_account': '💼 Личный кабинет',
    'support': '👨🏻‍💻 Тех. поддержка',
    'about': '📘 О проекте',
}

kb_menu = ReplyKeyboardMarkup(
    keyboard=[
        [
            KeyboardButton(text=kb_menu_text['lottery']),
        ],
        [
            KeyboardButton(text=kb_menu_text['personal_account']),
            KeyboardButton(text=kb_menu_text['support']),
        ],
        [
            KeyboardButton(text=kb_menu_text['about']),
        ],
    ],
    resize_keyboard=True
)
