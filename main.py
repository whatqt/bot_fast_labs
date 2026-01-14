import asyncio
from aiogram import Dispatcher, Bot
from config.settings import settings



async def main()-> None:
    '''запуск бота'''
    bot = Bot(
        token=settings.BOT_TOKEN
    )

    dp = Dispatcher()
    dp.startup.register(lambda: print("Бот запущен"))
    dp.shutdown.register(lambda: print("Бот остановлен"))
    await bot.delete_webhook(drop_pending_updates=True) 
    await dp.start_polling(bot)


if __name__ == "__main__":
    try:
        asyncio.run(main())
    except KeyboardInterrupt:
        pass
