from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from database.models.category import Categories

class CategoryRepo():
    def __init__(self, session: AsyncSession):
        self.__session = session

    async def get_list(self):
        statement = select(Categories)
        return await self.__session.scalars(statement)
    
    async def get_book_by_book_id(self, id: int):
        statement = select(Categories).where(Categories.id == id)

        return await self.__session.scalar(statement)
    
    async def get_price_by_book_id(self, id: int):
        book = await self.get_book_by_book_id(id)

        return book.price
    
    async def get_item_name_by_book_id(self, id: int):
        book = await self.get_book_by_book_id(id)

        return book.text
    
    async def get_description_by_book_id(self, id: int):
        book = await self.get_book_by_book_id(id)

        return book.description