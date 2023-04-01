from sqlalchemy import Column, BigInteger, Integer, String, sql
from utils.db_api.db_gino import TimedBaseModel


class Raffle(TimedBaseModel):
    __tablename__ = 'raffles'
    uuid = Column(String(200), primary_key=True)
    room_id = Column(BigInteger)
    lvl = Column(Integer)
    winner_id = Column(BigInteger, default=0)
    winning_amount = Column(Integer, default=0)

    query: sql.select
