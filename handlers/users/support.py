from aiogram import types
from aiogram.types import CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton

from filters import IsSubscriber
from handlers.users.start import check_subscription
from loader import dp, bot
from keyboards.default import kb_menu_text
from keyboards.inline import ikb_support, ikb_support_text, ikb_back_text, ikb_start_text


@dp.message_handler(IsSubscriber(), text=kb_menu_text['support'])
async def support(msg: [types.Message, CallbackQuery]):
    photo = types.InputFile('media/support.jpg')
    try:
        await msg.answer_photo(caption=' ', photo=photo, reply_markup=ikb_support)
    except AttributeError:
        await msg.message.edit_caption(caption=' ', reply_markup=ikb_support)


@dp.callback_query_handler(text=ikb_support_text['faq'])
async def faq(call: CallbackQuery):
    text_for_msg = '''<b>❔ Часто задаваемые вопросы ❔</b>
 
     <i>- Как быстро мне выведут деньги?</i>  
     - Зависит от выбранной платежной системы, обычно в течение суток.   
  
     <i>- Что будет, если я не найду 5 приглашенных?</i>  
     - Чат-бот их найдёт сам, но это займёт намного больше времени.  
  
     <i>- Что, если я найду больше 5 приглашенных?</i>  
     - Система чат-бота распределит лишних игроков по специальному алгоритму, что ускорит поднятие Вашего уровня и поможет другим игрокам.
     
     <i>- Что означает "реферальный взнос 1$"?</i>
     - Этот доллар уходит пригласившему Вас игроку. Также и Вы будете получать дополнительно 1$ за каждого приглашенного Вами игрока, который оплатит вход в лотерею (включая и первых пять приглашенных Вами игроков).
'''
    ikb = InlineKeyboardMarkup().add(InlineKeyboardButton(text=ikb_back_text['back'], callback_data='back_support'))
    await call.message.edit_caption(caption=text_for_msg, reply_markup=ikb)


@dp.callback_query_handler(text='back_support')
async def back_in_support(call: CallbackQuery):
    await support(msg=call)


@dp.callback_query_handler(text=ikb_start_text['checking'])
async def checking(call: CallbackQuery):
    await bot.answer_callback_query(call.id)
    await bot.delete_message(call.from_user.id, call.message.message_id)
    await check_subscription(call)
