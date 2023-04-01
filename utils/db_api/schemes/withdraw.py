from sqlalchemy import Column, BigInteger, String, Float, sql, Integer
from utils.db_api.db_gino import TimedBaseModel


class Withdraw(TimedBaseModel):
    __tablename__ = 'withdraws'
    order_id = Column(BigInteger, primary_key=True, autoincrement=True)
    user_id = Column(BigInteger)
    amount = Column(Integer)
    method = Column(String(50))
    address = Column(String(100))
    status = Column(String(20), default='New')

    query: sql.select
