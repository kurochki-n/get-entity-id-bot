import logging
import asyncio

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums.parse_mode import ParseMode
from aiogram.fsm.storage.memory import MemoryStorage

from config_reader import config
from handlers import setup_routers
from db import _sessionmaker, _engine, Base
from middlewares import DBSessionMiddleware

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[logging.StreamHandler()]
)

bot = Bot(
    token=config.BOT_TOKEN.get_secret_value(), 
    default=DefaultBotProperties(parse_mode=ParseMode.HTML)
)
dp = Dispatcher(storage=MemoryStorage())


async def start_polling() -> None:
    """
    Configure and start bot polling.

    Registers middlewares, routers, deletes webhook, and starts polling updates.
    """
    dp.message.middleware.register(DBSessionMiddleware(_sessionmaker))
    dp.include_router(setup_routers())
    await bot.delete_webhook(drop_pending_updates=True)
    await dp.start_polling(bot)


@dp.startup()
async def on_startup() -> None:
    """Create database tables on bot startup."""
    async with _engine.begin() as connection:
        await connection.run_sync(Base.metadata.create_all)


@dp.shutdown()
async def on_shutdown() -> None:
    """Dispose database engine on bot shutdown."""
    await _engine.dispose()


if __name__ == "__main__":
    asyncio.run(start_polling())
