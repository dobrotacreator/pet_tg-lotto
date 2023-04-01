from operator import and_
from asyncpg import UniqueViolationError
from sqlalchemy import desc
from utils.db_api.schemes.payment_cm import PaymentCm
from utils.db_api.schemes.payment_pp import PaymentPp
from utils.db_api.schemes.user import User
from utils.db_api.schemes.raffle import Raffle
from data import config
from utils.db_api.schemes.withdraw import Withdraw


async def counting_money():
    balances = await User.select('balance').gino.all()
    total = 0
    for balance in balances:
        total += balance.balance
    return total


async def check_args(args, user_id: int):
    if args == '':
        args = 0
        return args
    elif not args.isnumeric():
        args = 0
        return args
    elif args.isnumeric():
        if int(args) == user_id:
            args = 0
            return args
        elif await User.get(int(args)) is None:
            args = 0
            return args
        else:
            args = int(args)
            return args
    else:
        args = 0
        return args


async def add_or_update_user(user_id: int, user_full_name: str, user_tag: str, parent_id: int = 0, inviter_id: int = 0,
                             depth: int = 0, lvl: int = 0, buyers: int = 0, balance: int = 0, winning_amount: int = 0,
                             invites: int = 0, language: str = 'RUS', child_id_1: int = None, child_id_2: int = None,
                             child_id_3: int = None, child_id_4: int = None, child_id_5: int = None):
    try:
        user = User(user_id=user_id, user_full_name=user_full_name, user_tag=user_tag, parent_id=parent_id,
                    inviter_id=inviter_id, depth=depth, lvl=lvl, buyers=buyers, balance=balance,
                    winning_amount=winning_amount, invites=invites, language=language, child_id_1=child_id_1,
                    child_id_2=child_id_2,
                    child_id_3=child_id_3, child_id_4=child_id_4, child_id_5=child_id_5)
        await user.create()
    except UniqueViolationError:
        await update_user(user_id=user_id, user_full_name=user_full_name, user_tag=user_tag, parent_id=parent_id, language=language)


async def update_user(user_id: int, user_full_name: str, user_tag: str, parent_id: int, language: str = 'RUS'):
    user = await User.get(user_id)
    await user.update(user_full_name=user_full_name, user_tag=user_tag, parent_id=parent_id, language=language).apply()


async def update_user_names_and_lang(user_id: int, user_full_name: str, user_tag: str, language: str = 'RUS'):
    user = await User.get(user_id)
    await user.update(user_full_name=user_full_name, user_tag=user_tag, language=language).apply()


async def select_all_users():
    users = await User.query.gino.all()
    return users


async def top_up_user_balance(user_id: int, amount_for_adding: int):
    user = await User.get(user_id)
    await user.update(balance=user.balance + amount_for_adding).apply()


async def update_user_balance_after_win(user_id: int, amount_for_adding: int):
    user = await User.get(user_id)
    await top_up_user_balance(user_id, amount_for_adding)
    await user.update(winning_amount=user.winning_amount + amount_for_adding).apply()


async def buyers_up(user_id: int):
    user = await User.get(user_id)
    await user.update(buyers=user.buyers + 1).apply()


async def invites_up(user_id: int):
    user = await User.get(user_id)
    await user.update(invites=user.invites + 1).apply()


async def depth_up(parent_id: int, child_id: int):
    parent = await User.get(parent_id)
    user = await User.get(child_id)
    await user.update(depth=parent.depth + 1).apply()


async def check_and_update_child_with_buyers_up(parent_id: int, child_id: int):
    user = await User.get(parent_id)
    await buyers_up(parent_id)
    if user.child_id_1 is None:
        await user.update(child_id_1=child_id).apply()
    elif user.child_id_2 is None:
        await user.update(child_id_2=child_id).apply()
    elif user.child_id_3 is None:
        await user.update(child_id_3=child_id).apply()
    elif user.child_id_4 is None:
        await user.update(child_id_4=child_id).apply()
    elif user.child_id_5 is None:
        await user.update(child_id_5=child_id).apply()


async def user_distribution_in_tree(user_id: int):
    head = await User.get(config.admins_ids[0])
    user = await User.get(user_id)
    last_filled_depth = head.lvl - 1
    optimal_parent = await User.query.where(and_(and_(User.depth == last_filled_depth, User.user_id != user_id), User.buyers < 5)).order_by(
        desc(User.buyers)).gino.first()
    await user.update(parent_id=optimal_parent.user_id).apply()
    return optimal_parent.user_id


async def lvl_up(user_id: int):
    user = await User.get(user_id)
    await user.update(lvl=user.lvl + 1).apply()


async def select_user(user_id: int):
    user = await User.get(user_id)
    return user


async def select_list_for_three():
    list_of_users = await User.select('user_id', 'parent_id', 'user_full_name').gino.all()
    return list_of_users


async def create_raffle_or_false(uuid: str, room_id: int, lvl: int, winner_id: int, winning_amount: int):
    try:
        raffle = Raffle(uuid=uuid, room_id=room_id, lvl=lvl, winner_id=winner_id, winning_amount=winning_amount)
        await raffle.create()
        return True
    except UniqueViolationError:
        return False


async def update_winner_id_and_winning_amount(uuid: str, winner_id: int, winning_amount: int):
    room = await Raffle.get(uuid)
    await room.update(winner_id=winner_id, winning_amount=winning_amount).apply()


async def add_and_return_preorder_cm(user_id: int):
    pre_order = PaymentCm(user_id=user_id)
    await pre_order.create()
    return pre_order


async def update_order_cm(order_id: int, uuid: str = None, amount: str = None, payment_amount: str = None,
                          payer_amount: str = None,
                          payer_currency: str = None, currency: str = None, comments: str = None, network: str = None,
                          address: str = None, from_: str = None,
                          txid: str = None, payment_status: str = None, url: str = None, expired_at: int = None,
                          status: str = None, receipt_status: str = None, is_final: str = None,
                          additional_data: str = None, currencies: str = None):
    order = await PaymentCm.get(order_id)
    await order.update(uuid=uuid, amount=amount, payment_amount=payment_amount, payer_amount=payer_amount,
                       payer_currency=payer_currency, currency=currency, comments=comments, network=network,
                       address=address, from_=from_, txid=txid, payment_status=payment_status, url=url,
                       expired_at=expired_at,
                       status=status, receipt_status=receipt_status, is_final=is_final, additional_data=additional_data,
                       currencies=currencies).apply()


async def select_user_id_from_order_cm(order_id: int):
    order = await PaymentCm.query.where(PaymentCm.order_id == order_id).gino.first()
    return order.user_id


async def select_user_orders_cm(user_id: int):
    orders = PaymentCm.query.where(PaymentCm.user_id == user_id).order_by(
        desc(PaymentCm.created_at))
    return orders


async def check_user_orders_cm(orders):
    if await orders.where(PaymentCm.receipt_status == 'waiting').gino.first():
        return True


async def select_last_order_from_user_cm(user_id: int):
    last_order_from_user = await PaymentCm.query.where(PaymentCm.user_id == user_id).order_by(
        desc(PaymentCm.created_at)).gino.first()
    return last_order_from_user


async def add_and_return_preorder_pp(user_id: int):
    pre_order = PaymentPp(user_id=user_id, receipt_status='')
    await pre_order.create()
    return pre_order


async def update_order_pp(orderID: int, innerID: int, action: str, project: str, date_pay: str, payWay: str,
                          payed_from: str,
                          sum: str, currency: str, email: str, webmaster_profit: str, sign: str, receipt_status: str):
    order = await PaymentPp.get(innerID)
    await order.update(orderID=orderID, action=action, project=project, date_pay=date_pay,
                       payWay=payWay,
                       payed_from=payed_from, sum=sum, currency=currency, email=email,
                       webmaster_profit=webmaster_profit,
                       sign=sign, receipt_status=receipt_status).apply()


async def select_user_id_from_order_pp(orderID: int):
    order = await PaymentPp.query.where(PaymentPp.orderID == orderID).gino.first()
    return order.user_id


async def select_user_orders_pp(user_id: int):
    orders = PaymentPp.query.where(PaymentPp.user_id == user_id).order_by(
        desc(PaymentPp.created_at))
    return orders


async def check_user_waiting_orders_pp(user_id: int):
    if await PaymentPp.query.filter(
            PaymentPp.user_id.like(user_id) and PaymentPp.receipt_status.like('paid')).gino.first():
        return True


async def select_last_order_from_user_pp(user_id: int):
    last_order_from_user = await PaymentPp.query.where(PaymentCm.user_id == user_id).order_by(
        desc(PaymentPp.created_at)).gino.first()
    return last_order_from_user


async def create_withdraw_order(user_id: int, amount: float, method: str, address: str):
    order = Withdraw(user_id=user_id, amount=amount, method=method, address=address)
    await order.create()


async def select_last_withdraw(user_id: int):
    last_order = await Withdraw.query.where(Withdraw.user_id == user_id).order_by(
        desc(Withdraw.created_at)).gino.first()
    return last_order


async def update_withdraw_status(order, status: str):
    await order.update(status=status).apply()
