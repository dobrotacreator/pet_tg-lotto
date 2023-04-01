import hashlib
import aiohttp
from aiogram import types
from aiogram.dispatcher import FSMContext
from aiogram.types import CallbackQuery, InlineKeyboardMarkup, InlineKeyboardButton
from aiogram.utils.deep_linking import get_start_link
from data import config
from filters import IsSubscriber
from handlers.users.start import check_subscription
from keyboards.admin import ikb_admin_withdraw_text
from loader import dp, bot
from keyboards.default import kb_menu_text
from keyboards.inline import (
    ikb_personal_account,
    ikb_top_up_text,
    ikb_personal_account_text,
    ikb_back_text,
    ikb_back,
    ikb_back_button,
    ikb_withdraws,
    ikb_withdraws_text,
    ikb_top_up,
    ikb_personal_account_after,
    ikb_start_text,
)
from utils.db_api import quick_commands
from utils.db_api.schemes.user import User
from states import Withdraw, Transfer
from cryptomus import Client
from ast import literal_eval as le


@dp.message_handler(IsSubscriber(), text=kb_menu_text["personal_account"])
async def personal_account(msg: [types.Message, CallbackQuery]):
    user = await User.get(msg.from_user.id)
    text_for_msg = f"📲 <b>Личный кабинет:</b>\n\n➖➖➖➖➖➖➖➖➖➖\n🗄 ID: <code>{user.user_id}</code>\n➖➖➖➖➖➖➖➖➖➖\n\n💵 Баланс: <code>{user.balance}</code>$\n⬆️ Уровень: <code>{user.lvl}</code>lvl\n📊 Суммарный выигрыш: <code>{user.winning_amount}</code>$\n👥 В комнате под Вами: <code>{user.buyers}</code>\n\n➖➖➖➖➖➖➖➖➖➖"
    photo = types.InputFile("media/main.jpg")
    lvl = user.lvl
    if lvl == 0:
        current_ikb_for_personal_account = ikb_personal_account
    else:
        current_ikb_for_personal_account = ikb_personal_account_after
    try:
        await msg.answer_photo(
            photo=photo,
            caption=text_for_msg,
            reply_markup=current_ikb_for_personal_account,
        )
    except AttributeError:
        await msg.message.edit_caption(
            caption=text_for_msg, reply_markup=current_ikb_for_personal_account
        )


@dp.callback_query_handler(text=ikb_personal_account_text["top_up"])
async def top_up(call: CallbackQuery):
    await call.message.edit_caption(
        caption=f"<b>💰 Выберите метод пополнения баланса.</b>\n❗ Действует обязательный реферальный взнос в размере <code>{config.INVITE_PROFIT}</code>$",
        reply_markup=ikb_top_up,
    )


# @dp.callback_query_handler(text=ikb_top_up_text['qiwi'])
# async def qiwi(call: CallbackQuery, state: FSMContext):
#     async with qiwi_p2p_client as client:
#         bill = await client.create_p2p_bill(amount=1, customer=Customer(account=f'{call.from_user.id}'))
#         shim_url = client.create_shim_url(bill)
#
#     ikb = InlineKeyboardMarkup(row_width=1, inline_keyboard=[
#         [InlineKeyboardButton(text='🔗 Оплатить', url=shim_url)],
#         [InlineKeyboardButton(text='✅ Проверить оплату', callback_data='check_qiwi')],
#     ]).add(ikb_back_button)
#
#     await call.message.edit_caption(
#         caption=f'<b>💰 Пополнение через {call.data}\n\n💳 Для оплаты нажмите на кнопку "Оплатить":</b>',
#         reply_markup=ikb)
#     await Payment.qiwi.set()
#     await state.update_data(bill=bill)
#
#
# @dp.callback_query_handler(state=Payment.qiwi, text='check_qiwi')
# async def handle_successful_qiwi_payment(call: CallbackQuery, state: FSMContext):
#     await bot.answer_callback_query(call.id)
#
#     async with state.proxy() as data:
#         bill: Bill = data.get("bill")
#     if await qiwi_p2p_client.check_if_bill_was_paid(bill):
#         await call.message.edit_caption(caption=f'💎 Ваш баланс успешно пополнен на <code>{config.AMOUNT_USD}</code>$')
#         await state.finish()
#     else:
#         ikb = InlineKeyboardMarkup(row_width=1, inline_keyboard=[
#             [InlineKeyboardButton(text='✅ Проверить оплату', callback_data='check_qiwi')],
#         ])
#         await call.message.edit_caption(caption="⏳ <b>Ожидаем оплату.</b>", reply_markup=ikb)
#
#
# @dp.message_handler(state=Payment.qiwi)
# async def some_msg_during_waiting_qiwi(msg: types.Message, state: FSMContext):
#     async with state.proxy() as data:
#         bill: Bill = data.get("bill")
#     if await qiwi_p2p_client.check_if_bill_was_paid(bill):
#         await msg.answer(text=f'💎 Ваш баланс успешно пополнен на <code>{config.AMOUNT_USD}</code>$')
#         await state.finish()
#     else:
#         ikb = InlineKeyboardMarkup(row_width=1, inline_keyboard=[
#             [InlineKeyboardButton(text='✅ Проверить оплату', callback_data='check_qiwi')],
#         ])
#         await msg.answer(text="⏳ <b>Пожалуйста, ожидайте.</b>", reply_markup=ikb)

#
# @dp.callback_query_handler(text=ikb_top_up_text['yoomoney'])
# async def crypto(call: CallbackQuery):
#     async with YooMoneyAPI(api_access_token=config.YM_TOKEN) as w:
#         print(await w.operation_history(records=50))
#     link = YooMoneyAPI.create_pay_form(
#         receiver="",
#         quick_pay_form="donate",
#         targets="donation",
#         payment_type="PC",
#         amount=50
#     )
#     ikb = InlineKeyboardMarkup(row_width=1, inline_keyboard=[
#         [InlineKeyboardButton(text='🔗 Оплатить', url=link)],
#         [InlineKeyboardButton(text='✅ Проверить оплату', callback_data='check_cm')],
#     ]).add(ikb_back_button)
#     await call.message.edit_caption(
#         caption=f'<b>💰 Пополнение через {call.data}\n\n💳 Для оплаты нажмите на кнопку "Оплатить":</b>',
#         reply_markup=ikb)


@dp.callback_query_handler(text=ikb_top_up_text["pp"])
@dp.callback_query_handler(text=ikb_top_up_text["crypto"])
async def primepayments(call: CallbackQuery):
    preorder = await quick_commands.add_and_return_preorder_pp(call.from_user.id)
    sign = hashlib.md5(
        bytes(config.PP_SECRET1, encoding="utf-8")
        + b"initPayment"
        + bytes(config.PP_ID, encoding="utf-8")
        + bytes(str(config.AMOUNT_USD), encoding="utf-8")
        + b"USD"
        + bytes(str(preorder.innerID), encoding="utf-8")
        + b"test@test.com"
    ).hexdigest()
    async with aiohttp.ClientSession() as s:
        async with s.get(
            f"https://pay.primepayments.io/API/v2?action=initPayment&project={config.PP_ID}&sum={config.AMOUNT_USD}&currency=USD&innerID={preorder.innerID}&email=test@test.com&sign={sign}"
        ) as resp:
            pp = le(await resp.text())
            pp_url = pp["result"].replace("\\", "")
    ikb = InlineKeyboardMarkup(
        row_width=1,
        inline_keyboard=[
            [InlineKeyboardButton(text="🔗 Оплатить", url=pp_url)],
        ],
    ).add(ikb_back_button)
    await call.message.edit_caption(
        caption=f'<b>💰 Пополнение через {call.data}\n\n<i>⚠️ Внимание. В связи с санкционными ограничениями метод вывода средств на кредитную/дебетовую карту доступен только владельцам карт РФ или Белкарт. Приносим извинения за доставленные неудобства</i>\n\n💳 Для оплаты нажмите на кнопку "Оплатить":</b>',
        reply_markup=ikb,
    )


# @dp.callback_query_handler(text=ikb_top_up_text['crypto'])
# async def crypto(call: CallbackQuery):
#     payment = Client.payment(config.CM_PAYMENT, config.CM_MERCHANT_ID)
#     preorder = await quick_commands.add_and_return_preorder_cm(call.from_user.id)
#     data = {
#         'amount': f'{config.AMOUNT_USD}',
#         'currency': 'USD',
#         'order_id': f'{preorder.order_id}',
#         'url_return': '',
#         'url_callback': config.NOTIF_URL + '/cryptomus',
#         'is_payment_multiple': False,
#         'lifetime': '7200',
#     }
#     result = payment.create(data)
#     ikb = InlineKeyboardMarkup(row_width=1, inline_keyboard=[
#         [InlineKeyboardButton(text='🔗 Оплатить', url=result['url'])],
#     ]).add(ikb_back_button)
#     await quick_commands.update_order_cm(uuid=result['uuid'], order_id=int(result['order_id']))
#     await call.message.edit_caption(
#         caption=f'<b>💰 Пополнение через {call.data}\n\n💳 Для оплаты нажмите на кнопку "Оплатить":</b>',
#         reply_markup=ikb)


# @dp.callback_query_handler(text='check_cm')
# async def check_cm(call: CallbackQuery):
#     await bot.answer_callback_query(call.id)
#
#     payment = Client.payment(config.CM_PAYMENT, config.CM_MERCHANT_ID)
#     last_order = await quick_commands.select_last_order_from_user_cm(call.from_user.id)
#     data = {
#         "uuid": last_order.uuid,
#         "order_id": f'{last_order.order_id}'
#     }
#     print(data)
#     result = payment.info(data)
#     await quick_commands.update_order_cm(uuid=result['uuid'], order_id=int(result['order_id']), amount=result['amount'],
#                                          payment_amount=result['payment_amount'], currency=result['currency'],
#                                          comments=result['comments'], network=result['network'],
#                                          address=result['address'], from_=result['from'], txid=result['txid'],
#                                          payment_status=result['payment_status'], url=result['url'],
#                                          expired_at=result['expired_at'], status=result['status'],
#                                          is_final=str(result['is_final']))
#     if result['status'] == 'paid':
#         await quick_commands.update_order_cm(order_id=result['order_id'], receipt_status='waiting')
#     if await quick_commands.check_user_orders_cm(
#             await quick_commands.select_user_orders_cm(call.from_user.id)):
#         amount = config.PRICE_USD
#         await call.message.edit_caption(caption=messages['success_top_up'])
#         await quick_commands.update_order_cm(order_id=result['order_id'], receipt_status='done')
#         await quick_commands.top_up_user_balance(user_id=call.from_user.id, amount_for_adding=amount)
#     else:
#         ikb = InlineKeyboardMarkup(row_width=1, inline_keyboard=[
#             [InlineKeyboardButton(text='✅ Проверить оплату', callback_data='check_cm')],
#         ])
#         await call.message.edit_caption(caption="⏳ <b>Ожидаем оплату.</b>", reply_markup=ikb)


@dp.callback_query_handler(text=ikb_personal_account_text["referral_system"])
async def referral_system(call: CallbackQuery):
    user = await User.get(call.from_user.id)
    childs = [
        await User.get(user.child_id_1),
        await User.get(user.child_id_2),
        await User.get(user.child_id_3),
        await User.get(user.child_id_4),
        await User.get(user.child_id_5),
    ]
    text_for_msg = f"👥 <b>Состав комнаты под Вами:</b>\n"
    if childs[0] is not None:
        for i, child in enumerate(childs):
            if child is not None:
                text_for_msg += f"\n{i + 1}. {child.user_id} <i>{child.user_full_name}</i> <code>{child.lvl}</code>lvl"
            else:
                break
    else:
        text_for_msg += "Пусто...\n"
    text_for_msg += """\n<code>
-----|------|--------------
 LVL | Приз | Награда
     |      | пригласившему
-----|------|--------------
 1   |  5$  |     10$
 2   | 10$  |     20$
...  | ...  |     ... 
 ∞   |  ×2  |      ×2
</code>\n"""
    ref_link = await get_start_link(payload=call.from_user.id)
    if user.lvl != 0:
        text_for_msg += f"\n🗣 <b>Покупателей по Вашей ссылке:</b> <code>{user.invites}</code>\n\n<b>👤 Ваша реферальная ссылка:</b>\n{ref_link}"
    else:
        text_for_msg += (
            f"\n🗣 <b>Для получения реферальной ссылки необходимо приобрести билет!</b>"
        )
    await call.message.edit_caption(caption=text_for_msg, reply_markup=ikb_back)


@dp.callback_query_handler(text=ikb_personal_account_text["withdraw"])
async def withdraw(call: CallbackQuery):
    await call.message.edit_caption(
        caption=f"<b>💰 Выберите метод вывода средств:</b>", reply_markup=ikb_withdraws
    )


@dp.callback_query_handler(text_startswith="withdraw_")
async def withdraw_button(call: CallbackQuery, state: FSMContext):
    await state.reset_state()
    method = ikb_withdraws_text[call.data[9:]]
    ikb = InlineKeyboardMarkup().add(
        InlineKeyboardButton(
            text=ikb_back_text["back"], callback_data=ikb_back_text["back"]
        )
    )
    last_order = await quick_commands.select_last_withdraw(call.from_user.id)
    user = await User.get(call.from_user.id)
    if not last_order or last_order.status != "New":
        await call.message.edit_caption(
            caption=f"<b>{method['text']}</b>\n💲 Комисcия: <code>{method['commission']}</code>\n\n 💵 Баланс: <code>{user.balance}</code>$ \n\n👇 Напишите целую сумму для вывода в $.\nМинимальная сумма: <code>{config.MIN_WITHDRAW}</code>$\nПример: <code>25</code>",
            reply_markup=ikb,
        )
        await state.update_data(method=method)
        await Withdraw.amount.set()
    else:
        await call.message.edit_caption(
            caption=f"⏳ У Вас уже имеется активная заявка. Пожалуйста, ожидайте подтверждения.",
            reply_markup=ikb,
        )


@dp.message_handler(state=Withdraw.amount)
async def write_amount(msg: types.Message, state: FSMContext):
    try:
        amount = int(msg.text)
        user = await User.get(msg.from_user.id)
        necessary = 2 * int(config.PRICE_USD)
        if amount < necessary:
            await msg.answer(
                f"⚠ Минимальная сумма для вывода: <code>{necessary}</code>$"
            )
        elif user.balance - amount < 0:
            await msg.answer(
                f"⚠ Недостаточно средств на балансе.\nВаш баланс: <code>{user.balance}</code>$"
            )
        else:
            await state.update_data(amount=amount)
            data = await state.get_data()
            ikb = InlineKeyboardMarkup().add(
                InlineKeyboardButton(
                    text="❌ Отмена", callback_data=ikb_back_text["back"]
                )
            )
            await msg.answer(
                f"✔ Отлично! Теперь введите адрес для выплаты.\nПример: <code>{data.get('method')['example']}</code>",
                reply_markup=ikb,
            )
            await Withdraw.address.set()
    except ValueError:
        await msg.answer("⚠ Неверный формат записи.")
        await state.finish()


@dp.message_handler(state=Withdraw.address)
async def write_amount(msg: types.Message, state: FSMContext):
    await state.update_data(user_id=msg.from_user.id)
    address = msg.text
    data = await state.get_data()
    if (
        (
            data.get("method")["text"]
            == ikb_withdraws_text["🪙 Криптовалюта USDT TRC-20"]["text"]
            and len(address) >= 15
            and address[:1] == "T"
        )
        or (len(address) >= len(data.get("method")["example"]))
    ) and address not in kb_menu_text.values():
        await state.update_data(address=address)
        data = await state.get_data()
        await quick_commands.create_withdraw_order(
            msg.from_user.id,
            float(data.get("amount")),
            data.get("method")["text"],
            data.get("address"),
        )
        await msg.answer(
            "⏳ Ваша заявка принята! Ожидайте одобрения, проверка занимает до 60 мин."
        )
        user = await User.get(msg.from_user.id)
        last_order = await quick_commands.select_last_withdraw(msg.from_user.id)
        ikb = InlineKeyboardMarkup(row_width=2).add(
            InlineKeyboardButton(
                text=ikb_admin_withdraw_text["accept"],
                callback_data=f"{ikb_admin_withdraw_text['accept']} {msg.from_user.id}",
            ),
            InlineKeyboardButton(
                text=ikb_admin_withdraw_text["reject"],
                callback_data=f"{ikb_admin_withdraw_text['reject']} {msg.from_user.id}",
            ),
        )
        await bot.send_message(
            config.control_withdraws[0],
            f"💵 <b>Пользователь создал заявку на выплату:</b>\n┣<i>ID:</i> {user.user_id}\n┣<i>Имя:</i> {user.user_full_name}\n┣<i>Тэг:</i> @{user.user_tag}"
            f"\n┣<i>Текущий баланс</i>: {user.balance}$\n┣<i>LVL:</i> {user.lvl}\n┣<i>Суммарный выигрыш:</i> {user.winning_amount}$\n┣<i>Глубина:</i> {user.depth}\n┣<i>Приглашенных:</i> {user.invites}"
            f"\n┣<i>Дата регистрации:</i> {user.created_at}\n┣<i>Рефералы:</i> {user.child_id_1} {user.child_id_2} {user.child_id_3} {user.child_id_4} {user.child_id_5}\n┗<i>Всего рефералов:</i> {user.buyers}"
            f"\n┃"
            f"\n┣<i>Сумма на вывод:</i> {last_order.amount}\n┣<i>Метод вывода:</i> {last_order.method}\n┗<i>Кошелек:</i> <code>{last_order.address}</code>",
            reply_markup=ikb,
        )
        await state.finish()
    else:
        await msg.answer("⚠ Неверный формат записи.")
        await state.finish()


@dp.callback_query_handler(text=ikb_personal_account_text["transfer"])
async def tranfer(call: CallbackQuery):
    ikb = InlineKeyboardMarkup().add(
        InlineKeyboardButton(
            text=ikb_back_text["back"], callback_data=ikb_back_text["back"]
        )
    )
    await call.message.edit_caption(
        caption=f"<b>📋 Введите ID пользователя, которому хотите подарить билет:</b>\n(Цена билета: <code>{config.PRICE_USD}</code>$ +<code>{config.INVITE_PROFIT}</code>$ - реферальный сбор)",
        reply_markup=ikb,
    )
    await Transfer.id.set()


@dp.message_handler(state=Transfer.id)
async def transfer_id(msg: types.Message, state: FSMContext):
    try:
        recipient_id = int(msg.text)
        recipient = await User.get(recipient_id)
        if recipient.lvl == 0:
            sender = await User.get(msg.from_user.id)
            amount = config.AMOUNT_USD
            if sender.balance - amount >= 0:
                sender_id = sender.parent_id
                await quick_commands.lvl_up(user_id=recipient_id)
                recipient_parent = recipient.parent_id
                if recipient_parent == 0:
                    recipient_parent = await quick_commands.user_distribution_in_tree(
                        user_id=recipient_id
                    )
                await quick_commands.depth_up(recipient_parent, recipient_id)

                try:
                    await bot.send_message(
                        config.logging_ids[0],
                        f"🎁 Подарок по ссылке <code>{recipient_parent}</code> от <code>{sender_id}</code>:\n┣ID: {recipient_id}\n┣Имя: {recipient.user_full_name}\n┗Тэг: @{recipient.user_tag}",
                    )
                    await bot.send_message(
                        recipient_parent,
                        f"💰 Покупка в комнате под Вами:\n┣ID: {recipient_id}\n┣Имя: {recipient.user_full_name}\n┗Тэг: @{recipient.user_tag}",
                    )
                except Exception:
                    pass

                await quick_commands.check_and_update_child_with_buyers_up(
                    parent_id=recipient_parent, child_id=recipient_id
                )
                inviter_id = recipient.inviter_id
                if inviter_id != 0:
                    try:
                        await bot.send_message(
                            inviter_id,
                            f"💰 Покупка по Вашей ссылке:\n┣ID: {recipient_id}\n┣Имя: {recipient.user_full_name}\n┗Тэг: @{recipient.user_tag}\n\n<b>Вы получаете <code>{config.INVITE_PROFIT}</code>$</b>",
                        )
                    except Exception:
                        pass

                    await quick_commands.update_user_balance_after_win(
                        inviter_id, config.INVITE_PROFIT
                    )
                    await quick_commands.invites_up(inviter_id)

                await msg.answer(
                    f"<b>✅ Покупка билета пользователю <code>{recipient_id}</code> успешно совершена.</b>"
                )
                await quick_commands.top_up_user_balance(
                    user_id=msg.from_user.id, amount_for_adding=-amount
                )

                try:
                    await bot.send_message(
                        recipient_id,
                        text=f"🎁 Вам подарили лотерейный билет:\n┣ID: <code>{msg.from_user.id}</code>\n┣Имя: {msg.from_user.full_name}\n┗Тэг: @{msg.from_user.username}\n\n<b>Желаем удачи!</b>",
                    )
                except Exception:
                    pass

                await state.finish()
            else:
                await msg.answer(
                    f"⚠ Недостаточно средств на балансе.\nВаш баланс: <code>{sender.balance}</code>$"
                )
                await state.finish()
        else:
            await msg.answer("⚠ Пользователь не найден.")
            await state.finish()
    except ValueError:
        await msg.answer("⚠ Неверный формат записи.")
        await state.finish()


@dp.callback_query_handler(state="*", text=ikb_back_text["back"])
async def back_in_personal_account(call: CallbackQuery, state: FSMContext):
    await state.finish()
    try:
        await personal_account(msg=call)
    except Exception:
        await bot.delete_message(call.from_user.id, call.message.message_id)


@dp.callback_query_handler(text=ikb_start_text["checking"])
async def checking(call: CallbackQuery):
    await bot.answer_callback_query(call.id)
    await bot.delete_message(call.from_user.id, call.message.message_id)
    await check_subscription(call)
