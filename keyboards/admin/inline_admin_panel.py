from aiogram.types import InlineKeyboardMarkup, InlineKeyboardButton
from keyboards.inline import ikb_back_button

ikb_admin_panel_text = {
    'mailing': '✉ Рассылка',
    'search': '🔍 Поиск по ID',
    'cash': '🏦 Денег в боте'
}

ikb_mailing_text = {
    'add_photo': '🖼 Добавить фото',
    'next': '➡ Далее',
}

ikb_admin_top_up_text = {
    'adm_pm': '📩 Личное сообщение',
    'top_up': '💵 Пополнить баланс',
    'update': '🔄 Обновить',
    'cancel': '❌ Отмена',
}

ikb_admin_panel = InlineKeyboardMarkup(row_width=1,
                                       inline_keyboard=[
                                           [
                                               InlineKeyboardButton(text=ikb_admin_panel_text['mailing'],
                                                                    callback_data=ikb_admin_panel_text['mailing']),
                                           ],
                                           [
                                               InlineKeyboardButton(text=ikb_admin_panel_text['search'],
                                                                    callback_data=ikb_admin_panel_text['search']),
                                           ],
                                           [
                                               InlineKeyboardButton(text=ikb_admin_panel_text['cash'],
                                                                    callback_data=ikb_admin_panel_text['cash']),
                                           ]
                                       ])

ikb_next_button = InlineKeyboardButton(text=ikb_mailing_text['next'],
                                       callback_data=ikb_mailing_text['next'])

ikb_mailing_next = InlineKeyboardMarkup(row_width=1,
                                        inline_keyboard=[
                                            [
                                                ikb_next_button
                                            ],
                                            [
                                                ikb_back_button
                                            ]
                                        ])

ikb_mailing_add_photo = InlineKeyboardMarkup(row_width=2,
                                             inline_keyboard=[
                                                 [
                                                     InlineKeyboardButton(text=ikb_mailing_text['add_photo'],
                                                                          callback_data=ikb_mailing_text['add_photo']),
                                                     ikb_next_button
                                                 ],
                                                 [
                                                     ikb_back_button
                                                 ]
                                             ])

ikb_admin_top_up = InlineKeyboardMarkup(row_width=1,
                                        inline_keyboard=[
                                            [
                                                InlineKeyboardButton(text=ikb_admin_top_up_text['adm_pm'],
                                                                     callback_data=ikb_admin_top_up_text['adm_pm']),

                                            ],
                                            [
                                                InlineKeyboardButton(text=ikb_admin_top_up_text['top_up'],
                                                                     callback_data=ikb_admin_top_up_text['top_up']),

                                            ],
                                            [
                                                InlineKeyboardButton(text=ikb_admin_top_up_text['update'],
                                                                     callback_data=ikb_admin_top_up_text['update']),

                                            ],
                                            [
                                                ikb_back_button
                                            ]
                                        ])

ikb_cancel = InlineKeyboardMarkup(row_width=1,
                                  inline_keyboard=[
                                      [
                                          InlineKeyboardButton(text=ikb_admin_top_up_text['cancel'],
                                                               callback_data=ikb_admin_top_up_text['cancel'])
                                      ]
                                  ])
