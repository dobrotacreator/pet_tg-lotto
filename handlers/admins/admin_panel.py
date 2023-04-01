from asyncio import sleep
from aiogram import types
from aiogram.dispatcher import FSMContext
from aiogram.dispatcher.filters import Command
from aiogram.types import CallbackQuery
from data import config
from keyboards.admin import ikb_admin_panel, ikb_admin_panel_text, ikb_mailing_add_photo, ikb_mailing_text, \
    ikb_mailing_next, ikb_admin_top_up, ikb_admin_top_up_text, ikb_cancel
from keyboards.inline import ikb_back, ikb_back_text
from loader import dp, bot
from states import Mailing
from states.admin_top_up import TopUp
from text_for_messages import messages
from utils.db_api import quick_commands
from utils.db_api.schemes.user import User


@dp.message_handler(Command('admin'), chat_id=config.admins_ids)
async def command_admin(msg: [types.Message, CallbackQuery]):
    text = '⚙ Админ-панель'
    try:
        await msg.answer(text, reply_markup=ikb_admin_panel)
    except TypeError:
        await msg.message.edit_text(text, reply_markup=ikb_admin_panel)


@dp.callback_query_handler(text=ikb_admin_panel_text['mailing'])
async def mailing(call: CallbackQuery):
    await call.message.edit_text('✏ Введите текст для рассылки:', reply_markup=ikb_back)
    await Mailing.text.set()


@dp.message_handler(state=Mailing.text)
async def text_mailing(msg: types.Message, state: FSMContext):
    answer = msg.text
    await state.update_data(text=answer)
    await msg.answer(text=answer)
    await msg.answer('Отлично! Желаете добавить фото?', reply_markup=ikb_mailing_add_photo)


@dp.callback_query_handler(state=Mailing.text, text=ikb_mailing_text['add_photo'])
async def add_photo(call: CallbackQuery):
    await call.message.edit_text('Пришлите фото:', reply_markup=ikb_back)
    await Mailing.photo.set()


@dp.message_handler(state=Mailing.photo, content_types=types.ContentType.PHOTO)
async def mailing_with_photo(msg: types.Message, state: FSMContext):
    photo_file_id = msg.photo[-1].file_id
    await state.update_data(photo=photo_file_id)
    data = await state.get_data()
    text = data.get('text')
    photo = data.get('photo')
    await msg.answer_photo(photo=photo, caption=text, reply_markup=ikb_mailing_next)


@dp.message_handler(state=Mailing.photo)
async def not_photo(msg: types.Message, state: FSMContext):
    await msg.answer('⚠ Неверный формат.')
    await state.finish()


@dp.callback_query_handler(state=Mailing.text, text=ikb_mailing_text['next'])
async def start_mailing(call: CallbackQuery, state: FSMContext):
    users = await quick_commands.select_all_users()
    data = await state.get_data()
    text = data.get('text')
    await bot.send_message(config.logging_ids[0], text=f'⏳ <code>Рассылка началась...</code>\n\n\n{text}')
    await call.message.edit_text('⏳ Рассылка началась...')
    await state.finish()
    for user in users:
        try:
            await bot.send_message(user.user_id, text=text)
            await sleep(0.5)
        except Exception:
            pass
    await bot.send_message(config.logging_ids[0], text='✅ Рассылка завершена.')
    await call.message.answer('✅ Рассылка завершена.')


@dp.callback_query_handler(state=Mailing.photo, text=ikb_mailing_text['next'])
async def start_mailing_with_photo(call: CallbackQuery, state: FSMContext):
    await call.message.edit_reply_markup()
    users = await quick_commands.select_all_users()
    data = await state.get_data()
    text = data.get('text')
    photo = data.get('photo')
    await bot.send_photo(config.logging_ids[0], photo=photo, caption=f'⏳ <code>Рассылка началась...</code>\n\n\n{text}')
    await call.message.answer('⏳ Рассылка началась...')
    await state.finish()
    for user in users:
        try:
            await bot.send_photo(user.user_id, photo=photo, caption=text)
            await sleep(0.5)
        except Exception:
            pass
    await bot.send_message(config.logging_ids[0], text='✅ Рассылка завершена.')
    await call.message.answer('✅ Рассылка завершена.')


@dp.callback_query_handler(text=ikb_admin_panel_text['search'])
async def search_by_id(call: CallbackQuery):
    await call.message.edit_text('🔍 Введите ID пользователя:', reply_markup=ikb_back)
    await TopUp.id.set()


@dp.message_handler(state=TopUp.id)
async def find_user(msg: types.Message, state: FSMContext):
    user_id = msg.text
    if user_id.isdigit():
        user_id = int(user_id)
        user = await User.get(user_id)
        if user is not None:
            await state.update_data(user_id=user_id)
            await msg.answer(
                f'👤 <b>Информация о пользователе:</b>\n┣<i>ID:</i> {user.user_id}\n┣<i>Имя:</i> {user.user_full_name}\n┣<i>Тэг:</i> @{user.user_tag}'
                f'\n┣<i>Текущий баланс</i>: {user.balance}$\n┣<i>LVL:</i> {user.lvl}\n┣<i>Суммарный выигрыш:</i> {user.winning_amount}$\n┣<i>Глубина:</i> {user.depth}'
                f'\n┣<i>Дата регистрации:</i> {user.created_at}\n┣<i>Рефералы:</i> {user.child_id_1} {user.child_id_2} {user.child_id_3} {user.child_id_4} {user.child_id_5}\n┗<i>Всего рефералов:</i> {user.buyers}',
                reply_markup=ikb_admin_top_up)
        else:
            await msg.answer('⚠ Пользователя нет в базе.')
            await state.finish()
    else:
        await msg.answer('⚠ Неверный формат записи.')
        await state.finish()


@dp.callback_query_handler(state=TopUp.id, text=ikb_admin_top_up_text['adm_pm'])
async def admin_pm(call: CallbackQuery):
    await call.message.edit_text('✏ Введите текст для личного сообщения:', reply_markup=ikb_cancel)
    await TopUp.text.set()


@dp.message_handler(state=TopUp.text)
async def top_up_amount(msg: types.Message, state: FSMContext):
    text = msg.text
    data = await state.get_data()
    user_id = data.get('user_id')
    await bot.send_message(user_id, text)
    await msg.answer(f'✅ Сообщение для {user_id} успешно отправлено:\n\n{text}')
    await state.finish()


@dp.callback_query_handler(state=TopUp.id, text=ikb_admin_top_up_text['top_up'])
async def admin_top_up(call: CallbackQuery):
    await call.message.edit_text('✏ Введите целую сумму на которую необходимо пополнить счет в $:',
                                 reply_markup=ikb_cancel)
    await TopUp.amount.set()


@dp.message_handler(state=TopUp.amount)
async def top_up_amount(msg: types.Message, state: FSMContext):
    try:
        amount = int(msg.text)
        data = await state.get_data()
        user_id = data.get('user_id')
        user = await User.get(user_id)
        await quick_commands.top_up_user_balance(user_id, amount)
        await bot.send_message(user_id, messages['success_top_up'])
        await msg.answer(
            f'👤 <b>Информация о пользователе:</b>\n┣<i>ID:</i> {user.user_id}\n┣<i>Имя:</i> {user.user_full_name}\n┣<i>Тэг:</i> @{user.user_tag}'
            f'\n┣<i>Текущий баланс</i>: {user.balance}$\n┣<i>LVL:</i> {user.lvl}\n┣<i>Суммарный выигрыш:</i> {user.winning_amount}$\n┣<i>Глубина:</i> {user.depth}'
            f'\n┣<i>Дата регистрации:</i> {user.created_at}\n┣<i>Рефералы:</i> {user.child_id_1} {user.child_id_2} {user.child_id_3} {user.child_id_4} {user.child_id_5}\n┗<i>Всего рефералов:</i> {user.buyers}',
            reply_markup=ikb_admin_top_up)
        await TopUp.id.set()
    except Exception:
        await msg.answer('⚠ Неверный формат записи.')
        await state.finish()


@dp.callback_query_handler(state=[TopUp.id, TopUp.amount], text=ikb_admin_top_up_text['update'])
@dp.callback_query_handler(state=[TopUp.id, TopUp.amount], text=ikb_admin_top_up_text['cancel'])
async def cancel(call: CallbackQuery, state: FSMContext):
    await bot.answer_callback_query(call.id)
    data = await state.get_data()
    user_id = data.get('user_id')
    user = await User.get(user_id)
    await call.message.edit_text(
        f'👤 <b>Информация о пользователе:</b>\n┣<i>ID:</i> {user.user_id}\n┣<i>Имя:</i> {user.user_full_name}\n┣<i>Тэг:</i> @{user.user_tag}'
        f'\n┣<i>Текущий баланс</i>: {user.balance}$\n┣<i>LVL:</i> {user.lvl}\n┣<i>Суммарный выигрыш:</i> {user.winning_amount}$\n┣<i>Глубина:</i> {user.depth}\n┣<i>Приглашенных:</i> {user.invites}'
        f'\n┣<i>Дата регистрации:</i> {user.created_at}\n┣<i>Рефералы:</i> {user.child_id_1} {user.child_id_2} {user.child_id_3} {user.child_id_4} {user.child_id_5}\n┗<i>Всего рефералов:</i> {user.buyers}',
        reply_markup=ikb_admin_top_up)


@dp.callback_query_handler(text=ikb_admin_panel_text['cash'])
async def total_cash(call: CallbackQuery):
    total = await quick_commands.counting_money()
    await call.message.edit_text(f'🏦 Итого: <code>{total}</code>$', reply_markup=ikb_admin_panel)


@dp.callback_query_handler(state='*', text=ikb_back_text['back'])
async def back(call: CallbackQuery, state: FSMContext):
    await state.finish()
    await command_admin(msg=call)
