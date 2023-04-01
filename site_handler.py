# from sanic import Sanic
# from sanic.response import json
# from utils.db_api import quick_commands
# from loader import bot
# from utils.db_api.db_gino import db
# from data import config
#
# site_app = Sanic("site-handler-app")
#
#
# @site_app.route('/payment')
# async def handlerr(request):
#     MERCHANT_ID = request.args.get('MERCHANT_ID')
#     AMOUNT = request.args.get('AMOUNT')
#     intid = request.args.get('intid')
#     MERCHANT_ORDER_ID = request.args.get('MERCHANT_ORDER_ID')
#     P_EMAIL = request.args.get('P_EMAIL')
#     P_PHONE = request.args.get('P_PHONE')
#     CUR_ID = request.args.get('CUR_ID')
#     payer_account = request.args.get('payer_account')
#     us_key = request.args.get('us_key')
#     SIGN = request.args.get('SIGN')
#     COMISSION = request.args.get('COMISSION')
#     await db.set_bind(config.POSTGRES_URI)
#     await quick_commands.update_order(amount=AMOUNT, intid=int(intid), merchant_order_id=int(MERCHANT_ORDER_ID),
#                                       p_email=P_EMAIL,
#                                       p_phone=P_PHONE, cur_id=int(CUR_ID), payer_account=payer_account, us_key=us_key,
#                                       sign=SIGN, comission=COMISSION)
#     user_id = await quick_commands.select_user_id_from_order(merchant_order_id=int(MERCHANT_ORDER_ID))
#     await bot.send_message(user_id, 'Ваш баланс успешно пополнен')
#     await quick_commands.top_up_user_balance(user_id, int(config.AMOUNT))
#     return json({
#         'MERCHANT_ID': MERCHANT_ID,
#         'AMOUNT': AMOUNT,
#         'intid': intid,
#         'MERCHANT_ORDER_ID': MERCHANT_ORDER_ID,
#         'P_EMAIL': P_EMAIL,
#         'P_PHONE': P_PHONE,
#         'CUR_ID': CUR_ID,
#         'payer_account': payer_account,
#         'us_key': us_key,
#         'SIGN': SIGN
#     })
#
#
# @site_app.route('/qiwi')
# async def handler(request):
#     print(request.json)
#
#
# @site_app.route('/cryptomus')
# async def handler(request):
#     print(request.json)
#     # MERCHANT_ID = request.args.get('MERCHANT_ID')
#     # AMOUNT = request.args.get('AMOUNT')
#     # intid = request.args.get('intid')
#     # MERCHANT_ORDER_ID = request.args.get('MERCHANT_ORDER_ID')
#     # P_EMAIL = request.args.get('P_EMAIL')
#     # P_PHONE = request.args.get('P_PHONE')
#     # CUR_ID = request.args.get('CUR_ID')
#     # payer_account = request.args.get('payer_account')
#     # us_key = request.args.get('us_key')
#     # SIGN = request.args.get('SIGN')
#     # COMISSION = request.args.get('COMISSION')
#     # await db.set_bind(config.POSTGRES_URI)
#     # await quick_commands.update_order(amount=AMOUNT, intid=int(intid), merchant_order_id=int(MERCHANT_ORDER_ID),
#     #                                   p_email=P_EMAIL,
#     #                                   p_phone=P_PHONE, cur_id=int(CUR_ID), payer_account=payer_account, us_key=us_key,
#     #                                   sign=SIGN, comission=COMISSION)
#     # user_id = await quick_commands.select_user_id_from_order(merchant_order_id=int(MERCHANT_ORDER_ID))
#     # await bot.send_message(user_id, 'Ваш баланс успешно пополнен')
#     # await quick_commands.update_user_balance(user_id, int(config.AMOUNT))
#     # return json({
#     #     'MERCHANT_ID': MERCHANT_ID,
#     #     'AMOUNT': AMOUNT,
#     #     'intid': intid,
#     #     'MERCHANT_ORDER_ID': MERCHANT_ORDER_ID,
#     #     'P_EMAIL': P_EMAIL,
#     #     'P_PHONE': P_PHONE,
#     #     'CUR_ID': CUR_ID,
#     #     'payer_account': payer_account,
#     #     'us_key': us_key,
#     #     'SIGN': SIGN
#     # })
#
#
# if __name__ == '__main__':
#     site_app.run(port=3001)
import hashlib
import os

from aiohttp import web, ClientSession
from data import config
from loader import bot
from text_for_messages import messages
from utils.db_api import quick_commands
from utils.db_api.db_gino import db
from utils.db_api.schemes.payment_cm import PaymentCm
from utils.db_api.schemes.payment_pp import PaymentPp
import jinja2  # шаблонизатор jinja2
import aiohttp_jinja2  # адаптация jinja2 к aiohttp
from ast import literal_eval as le
import urllib.parse

from utils.db_api.schemes.user import User

options = [
    {
        'title': 'Участники в группу TG',
        'current_price': 0.0387
    },
    {
        'title': 'Просмотры TG',
        'current_price': 0.1
    },
    {
        'title': 'Комментарии TG',
        'current_price': 60
    },
    {
        'title': 'Лайки INST',
        'current_price': 0.6
    },
    {
        'title': 'Подписчики INST',
        'current_price': 1.8
    },
    {
        'title': 'Комментарии INST',
        'current_price': 72
    },
    {
        'title': 'Просмотры INST',
        'current_price': 0.1
    },
    {
        'title': 'Лайки YT',
        'current_price': 9
    },
    {
        'title': 'Подписчики YT',
        'current_price': 18
    },
    {
        'title': 'Комментарии YT',
        'current_price': 120
    },
    {
        'title': 'Просмотры YT',
        'current_price': 8
    },
    {
        'title': 'Подписчики TT',
        'current_price': 3.5
    },
    {
        'title': 'Комментарии TT',
        'current_price': 70
    },
    {
        'title': 'Просмотры TT',
        'current_price': 0.1
    },
    {
        'title': 'Лайки VK',
        'current_price': 7.2
    },
    {
        'title': 'Подписчики VK',
        'current_price': 5
    },
    {
        'title': 'Комментарии VK',
        'current_price': 128
    },
    {
        'title': 'Репосты VK',
        'current_price': 11
    },
    {
        'title': 'BRONZE',
        'current_price': 2990
    },
    {
        'title': 'SILVER',
        'current_price': 5990
    },
    {
        'title': 'GOLD',
        'current_price': 15990
    },
]
services = [
    # {
    #     'title': 'Цены указаны за 100шт.',
    #     'old_price': '',
    #     'current_price': ''
    # },
    # {
    #     'title': 'Telegram',
    #     'old_price': '',
    #     'current_price': ''
    # },
    {
        'title': 'Members per group',
        'old_price': '0.0467',
        'current_price': '0.0387',
        'img': 'static/img/tg.png',
        'url': '?service=0'
    },
    {
        'title': 'Views',
        'old_price': '',
        'current_price': '0.0013',
        'img': 'static/img/tg.png',
        'url': '?service=1'
    },
    {
        'title': 'Comments',
        'old_price': '0.96',
        'current_price': '0.8',
        'img': 'static/img/tg.png',
        'url': '?service=2'
    },
    # {
    #     'title': 'Instagram',
    #     'old_price': '',
    #     'current_price': ''
    # },
    {
        'title': 'Likes',
        'old_price': '',
        'current_price': '0.008',
        'img': 'static/img/inst.png',
        'url': '?service=3'
    },
    {
        'title': 'Subscribers',
        'old_price': '',
        'current_price': '0.024',
        'img': 'static/img/inst.png',
        'url': '?service=4'
    },
    {
        'title': 'Comments',
        'old_price': '',
        'current_price': '0.96',
        'img': 'static/img/inst.png',
        'url': '?service=5'
    },
    {
        'title': 'Views',
        'old_price': '0.0027',
        'current_price': '0.0013',
        'img': 'static/img/inst.png',
        'url': '?service=6'
    },
    # {
    #     'title': 'YouTube',
    #     'old_price': '',
    #     'current_price': ''
    # },
    {
        'title': 'Likes',
        'old_price': '0.1333',
        'current_price': '0.12',
        'img': 'static/img/youtube.jpeg',
        'url': '?service=7'
    },
    {
        'title': 'Subscribers',
        'old_price': '',
        'current_price': '0.24',
        'img': 'static/img/youtube.jpeg',
        'url': '?service=8'
    },
    {
        'title': 'Comments',
        'old_price': '',
        'current_price': '1.6',
        'img': 'static/img/youtube.jpeg',
        'url': '?service=9'
    },
    {
        'title': 'Views',
        'old_price': '',
        'current_price': '0.1067',
        'img': 'static/img/youtube.jpeg',
        'url': '?service=10'
    },
    # {
    #     'title': 'TikTok',
    #     'old_price': '',
    #     'current_price': ''
    # },
    {
        'title': 'Subscribers',
        'old_price': '',
        'current_price': '0.0467',
        'img': 'static/img/tiktok.png',
        'url': '?service=11'
    },
    {
        'title': 'Comments',
        'old_price': '',
        'current_price': '0.9333',
        'img': 'static/img/tiktok.png',
        'url': '?service=12'
    },
    {
        'title': 'Views',
        'old_price': '',
        'current_price': '0.0013',
        'img': 'static/img/tiktok.png',
        'url': '?service=13'
    },
    # {
    #     'title': 'VKontakte',
    #     'old_price': '',
    #     'current_price': ''
    # },
    {
        'title': 'Likes',
        'old_price': '',
        'current_price': '0.096',
        'img': 'static/img/vk.jpg',
        'url': '?service=14'
    },
    {
        'title': 'Subscribers',
        'old_price': '',
        'current_price': '0.0667',
        'img': 'static/img/vk.jpg',
        'url': '?service=15'
    },
    {
        'title': 'Comments',
        'old_price': '2.2133',
        'current_price': '1.7067',
        'img': 'static/img/vk.jpg',
        'url': '?service=16'
    },
    {
        'title': 'Reposts',
        'old_price': '',
        'current_price': '0.1467',
        'img': 'static/img/vk.jpg',
        'url': '?service=17'
    },
]


@aiohttp_jinja2.template("__index.html")
async def index(request):
    return {'services': services, 'options': options}


@aiohttp_jinja2.template("__about.html")
async def about(request):
    return {'services': services, 'options': options}


@aiohttp_jinja2.template("prices.html")
async def prices(request):
    return {'services': services, 'options': options}


@aiohttp_jinja2.template("popular.html")
async def popular(request):
    return {'services': services, 'options': options}


@aiohttp_jinja2.template("new.html")
async def new(request):
    return {'services': services, 'options': options}


@aiohttp_jinja2.template("thanks.html")
async def thanks(request):
    service = int(request.rel_url.query['service'])
    result = services[service]
    option = options[service]
    return {'result': result, 'option': option}


async def payment(request):
    count = request.rel_url.query['Count']
    price = request.rel_url.query['price']
    ammount = int(count) * float(price)
    sign = hashlib.md5(
        bytes(config.PP_SECRET1, encoding='utf-8') + b'initPayment' + bytes(config.PP_ID, encoding='utf-8') + bytes(
            str(ammount), encoding='utf-8') + b'USD' + b'test' + b'test@example.com').hexdigest()
    async with ClientSession() as s:
        async with s.get(
                f'https://pay.primepayments.io/API/v2?action=initPayment&project={config.PP_ID}&sum={ammount}&currency=USD&innerID=test&email=test@example.com&sign={sign}', ) as resp:
            pp = le(await resp.text())
            pp_url = pp['result'].replace('\\', '')
    raise web.HTTPFound(pp_url)


@aiohttp_jinja2.template("success.html")
async def success(request):
    return {'services': services, 'options': options}


@aiohttp_jinja2.template("fail.html")
async def fail(request):
    return {'services': services, 'options': options}


async def handle_primepayments(request):
    result = dict(urllib.parse.parse_qsl(await request.text()))
    await db.set_bind(config.POSTGRES_URI)
    await quick_commands.update_order_pp(orderID=int(result['orderID']), innerID=int(result['innerID']),
                                         action=result['action'],
                                         project=result['project'], date_pay=result['date_pay'],
                                         payWay=result['payWay'], payed_from=result.get('payed_from'),
                                         sum=result['sum'], currency=result['currency'], email=result['email'],
                                         webmaster_profit=result['webmaster_profit'], sign=result['sign'],
                                         receipt_status='done')
    order = await PaymentPp.get(int(result['innerID']))
    user_id = order.user_id
    amount = config.PRICE_USD
    await quick_commands.top_up_user_balance(user_id=user_id, amount_for_adding=amount)
    await bot.send_message(user_id, messages['success_top_up'])

    try:
        user = await User.get(user_id)
        await bot.send_message(-1001834304860, f'Оплата от <code>{user_id}</code> @{user.user_tag}:\n\n{result}')
    except Exception:
        pass

    return web.Response(text="OK")


async def handle_cryptomus(request):
    json = await request.json()
    result = json['result']
    await db.set_bind(config.POSTGRES_URI)
    await quick_commands.update_order_cm(uuid=result['uuid'], order_id=int(result['order_id']), amount=result['amount'],
                                         payment_amount=result['payment_amount'], currency=result['currency'],
                                         comments=result['comments'], network=result['network'],
                                         address=result['address'], from_=result['from'], txid=result['txid'],
                                         payment_status=result['payment_status'], url=result['url'],
                                         expired_at=result['expired_at'], status=result['status'],
                                         receipt_status='done',
                                         is_final=str(result['is_final']))
    order = await PaymentCm.get(int(result['order_id']))
    user_id = order.user_id
    amount = config.PRICE_USD
    await bot.send_message(user_id, messages['success_top_up'])
    await quick_commands.top_up_user_balance(user_id=user_id, amount_for_adding=amount)
    return web.Response(text=str(result))


def setup_routes(application):
    application.router.add_get("/", index, name='index')
    application.router.add_get("/about", about, name='about')
    application.router.add_get("/prices", prices, name='prices')
    application.router.add_get("/popular", popular, name='popular')
    application.router.add_get("/new", new, name='new')
    application.router.add_get("/thanks", thanks, name='thanks')
    application.router.add_get("/success", success, name='success')
    application.router.add_get("/fail", fail, name='fail')
    application.router.add_get("/payment", payment, name='payment')
    application.router.add_post("/primepayments", handle_primepayments)
    application.router.add_post("/cryptomus", handle_cryptomus)


def setup_external_libraries(application: web.Application) -> None:
    # указываем шаблонизатору, что html-шаблоны надо искать в папке templates
    application['static_root_url'] = '/static'
    STATIC_PATH = os.path.join(os.path.dirname(__file__), "static")
    application.router.add_static('/static/', STATIC_PATH, name='static')
    aiohttp_jinja2.setup(application, loader=jinja2.FileSystemLoader("templates"))


def setup_app(application):
    # настройка всего приложения состоит из:
    setup_external_libraries(application)  # настройки внешних библиотек, например шаблонизатора
    setup_routes(application)  # настройки роутера приложения


async def my_web_app():
    app = web.Application()
    setup_app(app)  # настраиваем приложение
    return app


if __name__ == "__main__":  # эта строчка указывает, что данный файл можно запустить как скрипт
    web.run_app(my_web_app())  # запускаем приложение
