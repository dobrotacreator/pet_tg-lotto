from aiogram import types
from aiogram.types import CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from filters import IsSubscriber
from handlers.users.start import check_subscription
from loader import dp, bot
from keyboards.default import kb_menu_text
from keyboards.inline import ikb_about, ikb_about_text, ikb_back_text, ikb_start_text


@dp.message_handler(IsSubscriber(), text=kb_menu_text['about'])
async def about(msg: [types.Message, CallbackQuery]):
    text_for_msg = '''⭐️ <b>Начало</b>
     Входной билет в игру стоит 5$ +1$ - реферальный взнос (больше ни на каком этапе игры вложений не требуется!)

⭐️ <b>Гарантированные реферальные  выплаты и система уровней</b>
     После покупки билета Вы получаете первый уровень. Далее необходимо пригласить 5 игроков (если у Вас это не получится, система со временем найдёт их Вам сама). Все игроки, которых Вы пригласите, уже имея пять рефералов, будут распределены на свободные места в игре и ускорят Ваше повышение уровня, и повышение уровней других игроков. 
     Как только у Вас накапливается пять приглашенных, Вы получаете второй уровень и гарантированные 10$. Когда приглашенные Вами игроки получают второй уровень (каждый должен получить 5 приглашенных), Вы получаете третий уровень и 20$. И так далее, каждый новый уровень — награда прошлого уровня Х2.

⭐️ <b>Дополнительно</b>
     Вы получаете 1$ за каждого приглашенного Вами игрока, который оплатит вход в лотерею (включая первых пять приглашенных).

⭐️ <b>Награды лотереи</b>
     Лотерея проходит между пятёркой приглашённых одним игроком человек. Как только все 5 человек достигают одного уровня, происходит розыгрыш между ними, шанс выиграть — 1 к 5. 
- <b>Первый уровень</b> (когда вы ещё даже не начали приглашать людей, но купили билет и в комнате с Вами набрались пять игроков) — Вы можете получить 5$ (вернуть сразу плату за вход)
- <b>Второй уровень</b> — возможно выиграть 10$ 
- И так далее. Каждый последующий уровень — приз прошлого уровня Х2.

<code>
-----|------|--------------
 LVL | Приз | Награда
     |      | пригласившему
-----|------|--------------
 1   |  5$  |     10$
 2   | 10$  |     20$
...  | ...  |     ... 
 ∞   |  ×2  |      ×2
</code>

❕ <i>Создатели игры не берут % с наград и участвуют в лотерее на таких же правах, как и остальные игроки.</i>

24/7Ⓒ'''

    try:
        await msg.answer(text_for_msg, reply_markup=ikb_about)
    except TypeError:
        await msg.message.edit_text(text=text_for_msg, reply_markup=ikb_about)


@dp.callback_query_handler(text=ikb_about_text['about'])
async def confirmation(call: CallbackQuery):
    text_for_msg = '''<b>Пользовательское соглашение</b>

    <i> - Чат-бот Лотто 5х5 создан в развлекательных целях и работает автономно.
     - Создатели чат-бота не вмешиваются в алгоритмы работы чат-бота и оказывают техподдержку игрокам по мере своих сил.
     - Создатели чат-бота принимают участие в игре на правах обычных игроков.
     - Игрок, вступая в игру, понимает и принимает все риски участия в азартных играх, а также подтверждает достижение возраста, с которого по законодательству страны проживания Игрока разрешено играть в азартные игры.
     - Игрок самостоятельно оформляет свой выигрыш и оплачивает налог, если это требуется по законодательству страны проживания Игрока.</i>'''
    ikb = InlineKeyboardMarkup().add(InlineKeyboardButton(text=ikb_back_text['back'], callback_data='back_about'))
    await call.message.edit_text(text=text_for_msg, reply_markup=ikb)


@dp.callback_query_handler(text='back_about')
async def back_in_about(call: CallbackQuery):
    await about(msg=call)


@dp.callback_query_handler(text=ikb_start_text['checking'])
async def checking(call: CallbackQuery):
    await bot.answer_callback_query(call.id)
    await bot.delete_message(call.from_user.id, call.message.message_id)
    await check_subscription(call)
