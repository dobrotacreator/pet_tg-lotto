from aiogram.types import CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from keyboards.admin import ikb_admin_withdraw_text
from loader import dp, bot
from utils.db_api import quick_commands
from utils.db_api.schemes.user import User


@dp.callback_query_handler(text_startswith=ikb_admin_withdraw_text['accept'])
async def accept_withdraw(call: CallbackQuery):
    user_id = int(call.data[10:])
    last_order = await quick_commands.select_last_withdraw(user_id)
    amount = last_order.amount
    user = await User.get(user_id)
    if last_order.status == 'New':
        if user.balance - amount >= 0:
            await quick_commands.top_up_user_balance(user_id, amount_for_adding=-amount)
            await quick_commands.update_withdraw_status(last_order, 'Accepted')
            ikb = InlineKeyboardMarkup(row_width=1).add(InlineKeyboardButton(text='✅', callback_data='✅'))
            await call.message.edit_reply_markup(reply_markup=ikb)
            await bot.send_message(user_id,
                                   '✅ Ваша заявка на вывод принята, ожидайте поступления средств на указанный счет.')
        else:
            ikb = InlineKeyboardMarkup(row_width=1).add(
                InlineKeyboardButton(text='ERROR with balance', callback_data='ERROR with balance'))
            await call.message.edit_reply_markup(reply_markup=ikb)
    else:
        ikb = InlineKeyboardMarkup(row_width=1).add(
            InlineKeyboardButton(text='ERROR with last order', callback_data='ERROR with last order'))
        await call.message.edit_reply_markup(reply_markup=ikb)


@dp.callback_query_handler(text_startswith=ikb_admin_withdraw_text['reject'])
async def cancel_withdraw(call: CallbackQuery):
    user_id = int(call.data[12:])
    last_order = await quick_commands.select_last_withdraw(user_id)
    if last_order.status == 'New':
        await quick_commands.update_withdraw_status(last_order, 'Rejected')
        ikb = InlineKeyboardMarkup(row_width=1).add(InlineKeyboardButton(text='❌', callback_data='❌'))
        await call.message.edit_reply_markup(reply_markup=ikb)
        await bot.send_message(user_id, '❌ Ваша заявка на вывод отклонена.')
    else:
        ikb = InlineKeyboardMarkup(row_width=1).add(
            InlineKeyboardButton(text='ERROR with last order', callback_data='ERROR with last order'))
        await call.message.edit_reply_markup(reply_markup=ikb)
