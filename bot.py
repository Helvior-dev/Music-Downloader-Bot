import os
import asyncio
import logging
from dotenv import load_dotenv
from aiogram import Bot, Dispatcher
from handlers import router
from middlewares import AuthMiddleware

async def main():
    # Setup logging
    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s - %(levelname)s - %(name)s - %(message)s",
    )
    
    # Load environment variables
    load_dotenv()
    
    bot_token = os.getenv("BOT_TOKEN")
    if not bot_token:
        logging.error("BOT_TOKEN is not set in the environment variables.")
        return
        
    bot = Bot(token=bot_token)
    dp = Dispatcher()
    
    # Register middleware
    dp.message.middleware(AuthMiddleware())
    
    # Include routers
    dp.include_router(router)
    
    logging.info("Starting bot polling...")
    
    # Drop pending updates and start polling
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)

if __name__ == "__main__":
    try:
        asyncio.run(main())
    except (KeyboardInterrupt, SystemExit):
        logging.info("Bot stopped.")
