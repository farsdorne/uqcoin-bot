import asyncio
import logging
import os
from aiogram import Bot, Dispatcher
from dotenv import load_dotenv
import database as db
from handlers import router

load_dotenv()

async def main():
    logging.basicConfig(level=logging.INFO)
    
    bot = Bot(token=os.getenv("BOT_TOKEN"))
    dp = Dispatcher()
    
    await db.init_db()
    dp.include_router(router)
    
    print("Бот запущен...")
    await dp.start_polling(bot)

if __name__ == "__main__":
    asyncio.run(main())
