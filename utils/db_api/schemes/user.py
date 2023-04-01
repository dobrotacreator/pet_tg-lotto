from sqlalchemy import Column, BigInteger, Integer, String, sql
from utils.db_api.db_gino import TimedBaseModel


class User(TimedBaseModel):
    __tablename__ = 'users'
    user_id = Column(BigInteger, primary_key=True, nullable=False)
    user_full_name = Column(String(200))
    user_tag = Column(String(200))
    parent_id = Column(BigInteger, nullable=True)
    inviter_id = Column(BigInteger, nullable=True)
    depth = Column(Integer, default=0)
    lvl = Column(Integer, default=0)
    buyers = Column(Integer, default=0)
    balance = Column(Integer, default=0)
    winning_amount = Column(Integer, default=0)
    invites = Column(Integer, default=0)
    language = Column(String(3), default='RUS')
    child_id_1 = Column(BigInteger, nullable=True)
    child_id_2 = Column(BigInteger, nullable=True)
    child_id_3 = Column(BigInteger, nullable=True)
    child_id_4 = Column(BigInteger, nullable=True)
    child_id_5 = Column(BigInteger, nullable=True)

    query: sql.select
