from sqlalchemy import Column, BigInteger, Integer, String, sql, Float
from utils.db_api.db_gino import TimedBaseModel


class PaymentPp(TimedBaseModel):
    __tablename__ = 'payments_pp'
    user_id = Column(BigInteger)
    orderID = Column(BigInteger, nullable=True)
    innerID = Column(BigInteger, primary_key=True, autoincrement=True)
    action = Column(String(20), nullable=True)
    project = Column(String(10), nullable=True)
    date_pay = Column(String(50), nullable=True)
    payWay = Column(String(10), nullable=True)
    payed_from = Column(String(20), nullable=True)
    sum = Column(String(10), nullable=True)
    currency = Column(String(10), nullable=True)
    email = Column(String(50), nullable=True)
    webmaster_profit = Column(String(10), nullable=True)
    sign = Column(String(50), nullable=True)
    receipt_status = Column(String(100), nullable=True)

    query: sql.select
