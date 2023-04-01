from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

ikb_buy_ticket_text = {
    'buy': '💵 Купить',
    'raffle': '🎁 Розыгрыш',
}


ikb_buy_ticket = InlineKeyboardMarkup(row_width=2,
                                      inline_keyboard=[
                                          [
                                              InlineKeyboardButton(text=ikb_buy_ticket_text['buy'],
                                                                   callback_data=ikb_buy_ticket_text['buy']),
                                              InlineKeyboardButton(text=ikb_buy_ticket_text['raffle'],
                                                                   callback_data=ikb_buy_ticket_text['raffle']),
                                          ]
                                      ])

ikb_after_buy_ticket = InlineKeyboardMarkup(row_width=2,
                                            inline_keyboard=[
                                                [
                                                    InlineKeyboardButton(text=ikb_buy_ticket_text['raffle'],
                                                                         callback_data=ikb_buy_ticket_text['raffle']),
                                                ]
                                            ])
