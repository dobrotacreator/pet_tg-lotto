from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton

from data import config
from .inline_back import ikb_back_button

ikb_personal_account_text = {
    'top_up': '💳 Пополнить 5$ +1$',
    'withdraw': '💎 Вывести',
    'transfer': '💸 Оплатить билет другу',
    'referral_system': '👥 Реферальная система'
}

ikb_top_up_text = {
    'pp': '💳 Карты 🥝 Qiwi 🟣 ЮMoney',
    'qiwi': '🥝 Qiwi | 💳 Карты РФ · Белкарт',
    'yoomoney': '🟣 ЮMoney | 💳 Карты РФ · Белкарт',
    'crypto': '🪙 Криптовалюты',
    'other': '💲 Другие методы',
}

ikb_withdraws_text = {
    '💳 Карты РФ': {'text': '💳 Карты РФ', 'example': '2200445557893654',
                    'commission': '1% / min: 40₽\n<i>Ваш банк может взимать дополнительную комиссию</i>'},
    '💳 Карты Белкарт': {'text': '💳 Карты Белкарт', 'example': '2200445557893654',
                         'commission': '6%\n<i>Ваш банк может взимать дополнительную комиссию</i>'},
    '🥝 Qiwi': {'text': '🥝 Qiwi', 'example': '74232497777', 'commission': '3%'},
    '🟣 ЮMoney': {'text': '🟣 ЮMoney', 'example': '4100123456789101', 'commission': '4%'},
    '📲 Моб. тел. РФ': {'text': '📲 Моб. тел. РФ', 'example': '74232497777', 'commission': '1%'},
    '🪙 Криптовалюта USDT TRC-20': {'text': '🪙 Криптовалюта USDT TRC-20',
                                    'example': 'TViQmMgxLtZBnAfuMszEfxr7EobviLLfMA',
                                    'commission': '1% + 1.5$ (network fee)'},
    'other': '💲 Другие методы',
}

ikb_personal_account = InlineKeyboardMarkup(row_width=2,
                                            inline_keyboard=[
                                                [
                                                    InlineKeyboardButton(text=ikb_personal_account_text['top_up'],
                                                                         callback_data=ikb_personal_account_text[
                                                                             'top_up']),
                                                    InlineKeyboardButton(text=ikb_personal_account_text['withdraw'],
                                                                         callback_data=ikb_personal_account_text[
                                                                             'withdraw']),
                                                ],
                                                [
                                                    InlineKeyboardButton(
                                                        text=ikb_personal_account_text['transfer'],
                                                        callback_data=ikb_personal_account_text['transfer']),
                                                ],
                                                [
                                                    InlineKeyboardButton(
                                                        text=ikb_personal_account_text['referral_system'],
                                                        callback_data=ikb_personal_account_text['referral_system']),
                                                ]
                                            ])

ikb_personal_account_after = InlineKeyboardMarkup(row_width=2,
                                                  inline_keyboard=[
                                                      [
                                                          InlineKeyboardButton(
                                                              text=ikb_personal_account_text['withdraw'],
                                                              callback_data=ikb_personal_account_text[
                                                                  'withdraw']),
                                                      ],
                                                      [
                                                          InlineKeyboardButton(
                                                              text=ikb_personal_account_text['transfer'],
                                                              callback_data=ikb_personal_account_text['transfer']),
                                                      ],
                                                      [
                                                          InlineKeyboardButton(
                                                              text=ikb_personal_account_text['referral_system'],
                                                              callback_data=ikb_personal_account_text[
                                                                  'referral_system']),
                                                      ]
                                                  ])

ikb_top_up = InlineKeyboardMarkup(row_width=1,
                                  inline_keyboard=[
                                      [
                                          InlineKeyboardButton(text=ikb_top_up_text['pp'],
                                                               callback_data=ikb_top_up_text['pp']),
                                      ],
                                      [
                                          InlineKeyboardButton(
                                              text=ikb_top_up_text['crypto'],
                                              callback_data=ikb_top_up_text['crypto']),
                                      ],
                                      [
                                          InlineKeyboardButton(
                                              text=ikb_top_up_text['other'],
                                              url=config.support_url[0]),
                                      ]
                                  ]).add(ikb_back_button)

ikb_withdraws = InlineKeyboardMarkup(row_width=1,
                                     inline_keyboard=[
                                         [
                                             InlineKeyboardButton(text=ikb_withdraws_text['💳 Карты РФ']['text'],
                                                                  callback_data='withdraw_' +
                                                                                ikb_withdraws_text['💳 Карты РФ'][
                                                                                    'text']),
                                         ],
                                         [
                                             InlineKeyboardButton(text=ikb_withdraws_text['💳 Карты Белкарт']['text'],
                                                                  callback_data='withdraw_' +
                                                                                ikb_withdraws_text['💳 Карты Белкарт'][
                                                                                    'text']),
                                         ],
                                         [
                                             InlineKeyboardButton(text=ikb_withdraws_text['🥝 Qiwi']['text'],
                                                                  callback_data='withdraw_' +
                                                                                ikb_withdraws_text['🥝 Qiwi']['text']),
                                         ],
                                         [
                                             InlineKeyboardButton(text=ikb_withdraws_text['🟣 ЮMoney']['text'],
                                                                  callback_data='withdraw_' +
                                                                                ikb_withdraws_text['🟣 ЮMoney'][
                                                                                    'text']),
                                         ],
                                         [
                                             InlineKeyboardButton(text=ikb_withdraws_text['📲 Моб. тел. РФ']['text'],
                                                                  callback_data='withdraw_' +
                                                                                ikb_withdraws_text['📲 Моб. тел. РФ'][
                                                                                    'text']),
                                         ],
                                         [
                                             InlineKeyboardButton(
                                                 text=ikb_withdraws_text['🪙 Криптовалюта USDT TRC-20']['text'],
                                                 callback_data='withdraw_' +
                                                               ikb_withdraws_text['🪙 Криптовалюта USDT TRC-20'][
                                                                   'text']),
                                         ],
                                         [
                                             InlineKeyboardButton(
                                                 text=ikb_top_up_text['other'],
                                                 url=config.support_url[0]),
                                         ]
                                     ]).add(ikb_back_button)
