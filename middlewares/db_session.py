from typing import Callable, Awaitable, Any, Dict

from aiogram import BaseMiddleware
from aiogram.types import Message
from sqlalchemy.ext.asyncio import async_sessionmaker


class DBSessionMiddleware(BaseMiddleware):
    """
    Middleware for providing database sessions to handlers.

    Creates a database session for each update and injects it into handler data.
    Automatically closes the session after handler execution.
    """

    def __init__(self, session_pool: async_sessionmaker) -> None:
        self._session_pool = session_pool
    
    async def __call__(
        self,
        handler: Callable[[Message, Dict[str, Any]], Awaitable[Any]],
        event: Message,
        data: Dict[str, Any]
    ) -> Any:
        async with self._session_pool() as db_session:
            data["db_session"] = db_session
            return await handler(event, data)
