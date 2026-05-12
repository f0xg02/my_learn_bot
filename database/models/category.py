from database.models import BaseModel
from sqlalchemy.orm import mapped_column, Mapped
from sqlalchemy import BigInteger

class Categories(BaseModel):
    __tablename__ = "Categories"

    id: Mapped[str] = mapped_column(primary_key=True)
    text: Mapped[str]
    description: Mapped[str]
    price: Mapped[int] = mapped_column(BigInteger)