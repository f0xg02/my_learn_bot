from database.models import BaseModel
from sqlalchemy.orm import mapped_column, Mapped
from sqlalchemy import BigInteger

class User(BaseModel):
    __tablename__ = "Users"

    tg_id: Mapped[int] = mapped_column(BigInteger, primary_key=True, unique=True)

    balance: Mapped[int] = mapped_column(BigInteger)
    cnt: Mapped[int] = mapped_column(BigInteger)