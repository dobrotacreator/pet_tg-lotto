from aiogram import types
from aiogram.types import CallbackQuery
from filters import IsSubscriber
from handlers.users.start import check_subscription
from loader import dp, bot
from keyboards.default import kb_menu_text
from keyboards.inline import ikb_buy_ticket, ikb_buy_ticket_text, ikb_after_buy_ticket, ikb_start_text
from utils.db_api import quick_commands
from data import config
from utils.db_api.schemes.user import User
import random
from PIL import Image, ImageDraw, ImageFont


@dp.message_handler(IsSubscriber(), text=kb_menu_text['lottery'])
async def lottery(msg: types.Message):
    user = await User.get(msg.from_user.id)
    try:
        if await User.get(user.parent_id):
            parent = await User.get(user.parent_id)
            winning_amount = 2 ** (parent.lvl - 1) * int(config.PRICE_USD)
            text_for_msg = f'🤑 <b>Пора играть!</b>\nСумма текущего розыгрыша: <code>{winning_amount}</code>$'
        else:
            text_for_msg = f'🤑 <b>Пора играть!</b>'
    except AttributeError:
        text_for_msg = f'🤑 <b>Пора играть!</b>'
    lvl = user.lvl
    photo = types.InputFile('media/lottery.jpg')
    if lvl == 0:
        current_ikb_for_buy_ticket = ikb_buy_ticket
    else:
        current_ikb_for_buy_ticket = ikb_after_buy_ticket
    await msg.answer_photo(photo=photo, caption=text_for_msg, reply_markup=current_ikb_for_buy_ticket)


@dp.callback_query_handler(text=ikb_buy_ticket_text['buy'])
async def buy(call: CallbackQuery):
    await bot.answer_callback_query(call.id)

    user_id = call.from_user.id
    user = await User.get(user_id)
    balance = user.balance
    price = int(config.PRICE_USD)
    if balance < price:
        await call.message.edit_caption(
            caption=f'⚠ <b>Недостаточно средств, пополните баланс в личном кабинете.</b>\nВаш баланс: <code>{balance}</code>$.\nЦена билета: <code>{price}</code>$',
            reply_markup=ikb_buy_ticket)
    elif balance >= price:
        await quick_commands.top_up_user_balance(user_id=user_id, amount_for_adding=-price)
        await quick_commands.lvl_up(user_id=user_id)
        if user.inviter_id != 0:
            inviter = await User.get(user.inviter_id)
            if inviter.buyers < 5:
                parent_id = user.inviter_id
                await quick_commands.add_or_update_user(user_id=call.from_user.id,
                                                        user_full_name=call.from_user.full_name,
                                                        user_tag=call.from_user.username, parent_id=parent_id)
            else:
                parent_id = await quick_commands.user_distribution_in_tree(user_id=user_id)
        else:
            parent_id = await quick_commands.user_distribution_in_tree(user_id=user_id)
        await quick_commands.depth_up(parent_id, user_id)
        await call.message.edit_caption(caption='✅ <b>Успешно! Билет приобретен.</b>',
                                        reply_markup=ikb_after_buy_ticket)

        try:
            parent = await User.get(parent_id)
            await bot.send_message(config.logging_ids[0],
                                   f'💰 Покупка по ссылке <i>{parent.user_full_name}</i> @{parent.user_tag} <code>{parent_id}</code>:\n┣ID: {user_id}\n┣Имя: {call.from_user.full_name}\n┗Тэг: @{call.from_user.username}')
            await bot.send_message(parent_id,
                                   f'💰 Покупка в комнате под Вами:\n┣ID: {user_id}\n┣Имя: {call.from_user.full_name}\n┗Тэг: @{call.from_user.username}')
        except Exception:
            pass

        await quick_commands.check_and_update_child_with_buyers_up(parent_id=parent_id, child_id=user_id)
        inviter_id = user.inviter_id
        if inviter_id != 0:
            await bot.send_message(inviter_id,
                                   f'💰 Покупка по Вашей ссылке:\n┣ID: {user_id}\n┣Имя: {call.from_user.full_name}\n┗Тэг: @{call.from_user.username}\n\n<b>Вы получаете <code>{config.INVITE_PROFIT}</code>$</b>')
            await quick_commands.update_user_balance_after_win(inviter_id, config.INVITE_PROFIT)
            await quick_commands.invites_up(inviter_id)

        await raffle(call)


@dp.callback_query_handler(text=ikb_buy_ticket_text['raffle'])
async def raffle(call: CallbackQuery):
    await bot.answer_callback_query(call.id)

    user = await User.get(call.from_user.id)
    if user.lvl == 0:
        await call.message.edit_caption(
            caption='❗ <b>Для участия в розыгрыше необходимо приобрести лотерейный билет!</b>',
            reply_markup=ikb_buy_ticket)
    else:
        parent = await User.get(user.parent_id)
        required_lvl = parent.lvl
        winning_amount = 2 ** (parent.lvl - 1) * int(config.PRICE_USD)
        childs = [await User.get(parent.child_id_1), await User.get(parent.child_id_2),
                  await User.get(parent.child_id_3), await User.get(parent.child_id_4),
                  await User.get(parent.child_id_5)]
        text_for_msg = f'👥 <b>Состав комнаты:</b>\n'
        for i, child in enumerate(childs):
            if child is not None:
                text_for_msg += f'\n{i + 1}. <code>{child.user_id}</code> <i>{child.user_full_name}</i> <code>{child.lvl}</code>lvl'
            else:
                text_for_msg += f'\n{i + 1}.'
        text_for_msg += f'\n\n<b>Сумма текущего розыгрыша:</b> <code>{winning_amount}</code>$'
        await call.message.edit_caption(caption=text_for_msg, reply_markup=ikb_after_buy_ticket)
        if await check_room_for_required_childs_and_lvl(childs, required_lvl) \
                and await quick_commands.create_raffle_or_false(uuid=f'{parent.user_id}_{parent.lvl}',
                                                                room_id=parent.user_id, lvl=parent.lvl, winner_id=0,
                                                                winning_amount=0) \
                and parent.buyers == 5:
            await raffle_and_notification(parent)


async def check_room_for_required_childs_and_lvl(childs, required_lvl):
    for child in childs:
        if child is None or child.lvl < required_lvl:
            return False
    return True


async def raffle_and_notification(parent):
    childs_ids = [parent.child_id_1, parent.child_id_2, parent.child_id_3, parent.child_id_4, parent.child_id_5]
    winner_id = childs_ids[random.randint(0, 4)]
    winner = await User.get(winner_id)
    winning_amount = 2 ** (parent.lvl - 1) * int(config.PRICE_USD)
    winning_amount_for_parent = 2 * winning_amount
    image_name = await create_winner_img(winner_id, winning_amount)
    await quick_commands.update_winner_id_and_winning_amount(uuid=f'{winner.parent_id}_{parent.lvl}',
                                                             winner_id=winner_id,
                                                             winning_amount=winning_amount)

    await quick_commands.update_user_balance_after_win(user_id=winner_id, amount_for_adding=winning_amount)
    for child_id in childs_ids:
        await bot.send_message(child_id, '🎉 Комната заполнилась. Розыгрыш начался!')
        await bot.send_photo(child_id, types.InputFile(image_name), caption='Результат ⬆', has_spoiler=True)

    try:
        await bot.send_message(config.logging_ids[0],
                               f'🎉 В комнате под {winner.parent_id} сыграли, он получает награду <code>{winning_amount_for_parent}</code>$.\n{winner_id} получает <code>{winning_amount}</code>$')
        await bot.send_message(winner.parent_id,
                               f'🎉 В комнате под Вами сыграли, вы получаете награду <code>{winning_amount_for_parent}</code>$.\n\n'
                               f'ℹ Проверьте состояние комнаты в которой Вы находитесь, нажав\n'
                               f'{kb_menu_text["lottery"]} -> {ikb_buy_ticket_text["raffle"]}')
    except Exception:
        pass

    await quick_commands.update_user_balance_after_win(user_id=winner.parent_id,
                                                       amount_for_adding=winning_amount_for_parent)
    await quick_commands.lvl_up(winner.parent_id)


async def create_winner_img(winner_id, winning_amount, template='500x500winner.png', font='LuckiestGuy-Regular.ttf'):
    W, H = 500, 500
    image = Image.open(f"media/{template}")
    font = ImageFont.truetype(f"media/{font}", 60)
    drawer = ImageDraw.Draw(image)
    message = f"{winner_id}\n\n{winning_amount}$"
    _, _, w, h = drawer.textbbox((0, 0), message, font=font)
    drawer.text(((W - w) / 2, 250), message, font=font, fill='black', align='center')
    image_name = f'media/winner_{winner_id}_{winning_amount}.png'
    image.save(image_name)
    return image_name


@dp.callback_query_handler(text=ikb_start_text['checking'])
async def checking(call: CallbackQuery):
    await bot.answer_callback_query(call.id)
    await bot.delete_message(call.from_user.id, call.message.message_id)
    await check_subscription(call)
