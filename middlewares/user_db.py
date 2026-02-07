import datetime
from typing import Callable, Awaitable, Dict, Any, Optional

from aiogram import BaseMiddleware
from aiogram.types import Message
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from db import User


class UserDataBaseMiddleware(BaseMiddleware):
    """
    Middleware for automatic user registration in the database.

    Checks if the user exists in the database on each incoming message.
    If the user is not found, creates a new record with Telegram user data.

    Requires 'db_session' key in data (AsyncSession).
    """

    async def __call__(
        self,
        handler: Callable[[Message, Dict[str, Any]], Awaitable[Any]],
        event: Message,
        data: Dict[str, Any]
    ) -> Any:
        db_session: AsyncSession = data["db_session"]
        user: Optional[User] = await db_session.scalar(select(User).where(User.id == event.from_user.id))
        
        if not user:
            user = User(
                id=event.from_user.id,
                is_bot=event.from_user.is_bot,
                first_name=event.from_user.first_name,
                last_name=event.from_user.last_name,
                username=event.from_user.username,
                language_code=event.from_user.language_code,
                is_premium=event.from_user.is_premium,
                created_at=datetime.datetime.now()
            )
            data["db_session"].add(user)
            await data["db_session"].commit()
        
        return await handler(event, data)
