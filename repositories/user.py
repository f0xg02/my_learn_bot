from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from database.models.user import User

class UserRepo():
    def __init__(self, session: AsyncSession):
        self.__session = session
    
    async def get_user_by_tg_id(self, tg_id: int):
        statement = select(User).where(User.tg_id == tg_id)

        return await self.__session.scalar(statement)
    
    async def create_user_n(self, tg_id: int, balance: int, cnt: int):
        user = await self.get_user_by_tg_id(tg_id)

        if not user:
            await self.create_user(tg_id, balance, cnt)
            await self.__session.commit()   

    async def create_user(self, tg_id: int, balance: int, cnt: int):
        user = User(tg_id=tg_id, balance=balance, cnt=cnt)
        self.__session.add(user)
    
    async def get_balance_by_tg_id(self, tg_id: int):
        user = await self.get_user_by_tg_id(tg_id)

        if not user:
            await self.create_user(tg_id, 0, 0)
            await self.__session.commit()
        else:
            return user.balance

    async def get_cnt_by_tg_id(self, tg_id: int):
        user = await self.get_user_by_tg_id(tg_id)

        if not user:
            await self.create_user(tg_id, 0, 0)
            await self.__session.commit()
        else:
            return user.cnt
        
    async def update_money_by_tg_id(self, tg_id: int, add: int):
        user = await self.get_user_by_tg_id(tg_id)

        if not user:
            await self.create_user(tg_id, 0, 0)
        else:
            user.balance += add
            self.__session.add(user)
        await self.__session.commit()

    async def update_cnt_by_tg_id(self, tg_id: int, add: int):
        user = await self.get_user_by_tg_id(tg_id)

        if not user:
            await self.create_user(tg_id, 0, 0)
        else:
            user.cnt += add
            self.__session.add(user)
        await self.__session.commit()
