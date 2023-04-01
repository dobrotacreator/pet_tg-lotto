from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

ikb_start_text = {
    "channel": "ℹ️ Подписаться",
    "checking": "✅ Проверить подписку",
    "url_channel": "",
}

ikb_start = InlineKeyboardMarkup(
    row_width=1,
    inline_keyboard=[
        [
            InlineKeyboardButton(
                text=ikb_start_text["channel"], url=ikb_start_text["url_channel"]
            ),
        ],
        [
            InlineKeyboardButton(
                text=ikb_start_text["checking"],
                callback_data=ikb_start_text["checking"],
            ),
        ],
    ],
)
