import asyncio
from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties

# Импорт для создания базы данных
import database.database

from handlers.common import common_router
from handlers.worker import worker_router
from handlers.employer import employer_router
from handlers.admin import admin_router
from config import TOKEN

async def main():
    bot = Bot(token=TOKEN, default=DefaultBotProperties(parse_mode="HTML"))
    dp = Dispatcher()
    dp.include_router(common_router)
    dp.include_router(worker_router)
    dp.include_router(employer_router)
    dp.include_router(admin_router)
    await dp.start_polling(bot)

if __name__ == '__main__':
    asyncio.run(main())