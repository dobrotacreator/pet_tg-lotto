import os
from dotenv import load_dotenv

load_dotenv()

BOT_TOKEN = str(os.getenv("BOT_TOKEN"))

admins_ids = [
    0,
]

logging_ids = [
    0,
]

control_withdraws = [
    0,
]

support_url = [
    "",
]

IP = os.getenv("IP")
PGUSER = str(os.getenv("PGUSER"))
PGPASSWORD = str(os.getenv("PGPASSWORD"))
DATABASE = str(os.getenv("DATABASE"))

POSTGRES_URI = f"postgresql://{PGUSER}:{PGPASSWORD}@{IP}/{DATABASE}"

NOTIF_URL = str(os.getenv("NOTIF_URL"))

MIN_WITHDRAW = 10
PRICE_USD = 5
PRICE_RU = 380
INVITE_PROFIT = 1
AMOUNT_USD = PRICE_USD + INVITE_PROFIT

PP_ID = str(os.getenv("PP_ID"))
PP_SECRET1 = str(os.getenv("PP_SECRET1"))

CM_PAYMENT = str(os.getenv("CM_PAYMENT"))
CM_MERCHANT_ID = str(os.getenv("CM_MERCHANT_ID"))

YM_TOKEN = str(os.getenv("YM_TOKEN"))
YM_CLIENT_ID = str(os.getenv("YM_CLIENT_ID"))
