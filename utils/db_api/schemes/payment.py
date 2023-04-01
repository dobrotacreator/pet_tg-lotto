from sqlalchemy import Column, BigInteger, Integer, String, sql, Float
from utils.db_api.db_gino import TimedBaseModel


class Payment(TimedBaseModel):
    __tablename__ = 'payments'
    user_id = Column(BigInteger, nullable=False)
    amount = Column(Float, nullable=True)
    intid = Column(BigInteger, nullable=True)
    merchant_order_id = Column(BigInteger, primary_key=True, autoincrement=True)
    p_email = Column(String(200), nullable=True)
    p_phone = Column(String(20), nullable=True)
    cur_id = Column(Integer, nullable=True)
    sign = Column(String(200), nullable=True)
    us_key = Column(String(200), nullable=True)
    payer_account = Column(String(50), nullable=True)
    comission = Column(String(20), nullable=True)

    query: sql.select
