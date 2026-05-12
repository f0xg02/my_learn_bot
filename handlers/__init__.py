from aiogram import Dispatcher
from handlers.start import router as start_router
from handlers.catalog import router as catalog_router
from handlers.profile import router as profile_router
from handlers.update import router as update_router
from handlers.update_by_user import router as update_by_user_router

def register_routes(dp: Dispatcher):
    dp.include_router(start_router)
    dp.include_router(catalog_router)
    dp.include_router(profile_router)
    dp.include_router(update_router)
    dp.include_router(update_by_user_router)