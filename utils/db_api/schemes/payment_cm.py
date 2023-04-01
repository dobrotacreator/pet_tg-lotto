from sqlalchemy import Column, BigInteger, Integer, String, sql, Float
from utils.db_api.db_gino import TimedBaseModel


class PaymentCm(TimedBaseModel):
    __tablename__ = 'payments_cm'
    user_id = Column(BigInteger)
    uuid = Column(String(200), nullable=True)
    order_id = Column(BigInteger, primary_key=True, autoincrement=True)
    amount = Column(String(30), nullable=True)
    payment_amount = Column(String(30), nullable=True)
    payer_amount = Column(String(30), nullable=True)
    payer_currency = Column(String(10), nullable=True)
    currency = Column(String(10), nullable=True)
    comments = Column(String(200), nullable=True)
    network = Column(String(20), nullable=True)
    address = Column(String(100), nullable=True)
    from_ = Column(String(100), nullable=True)
    txid = Column(String(100), nullable=True)
    payment_status = Column(String(100), nullable=True)
    url = Column(String(100), nullable=True)
    expired_at = Column(BigInteger, nullable=True)
    status = Column(String(100), nullable=True)
    receipt_status = Column(String(100), nullable=True)
    is_final = Column(String(10), nullable=True)
    additional_data = Column(String(200), nullable=True)
    currencies = Column(String(200), nullable=True)

    query: sql.select
