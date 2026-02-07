from typing import Optional
from datetime import datetime

from sqlalchemy import BigInteger, Boolean, String, DateTime
from sqlalchemy.orm import Mapped, mapped_column

from .base import Base


class User(Base):
    """
    SQLAlchemy model representing a Telegram user.

    Stores user information retrieved from Telegram API
    along with the registration timestamp.
    """

    __tablename__ = "users"

    id: Mapped[int] = mapped_column(BigInteger, primary_key=True, nullable=False)
    """Unique identifier for this user or bot. This number may have more than 32 significant bits and some programming languages may have difficulty/silent defects in interpreting it. But it has at most 52 significant bits, so a 64-bit integer or double-precision float type are safe for storing this identifier."""
    is_bot: Mapped[bool] = mapped_column(Boolean, nullable=False)
    """:code:`True`, if this user is a bot."""
    first_name: Mapped[str] = mapped_column(String, nullable=False)
    """User's or bot's first name."""
    last_name: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    """*Optional*. User's or bot's last name."""
    username: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    """*Optional*. User's or bot's username."""
    language_code: Mapped[Optional[str]] = mapped_column(String, nullable=True)
    """*Optional*. `IETF language tag <https://en.wikipedia.org/wiki/IETF_language_tag>`_ of the user's language."""
    is_premium: Mapped[Optional[bool]] = mapped_column(Boolean, nullable=True)
    """*Optional*. :code:`True`, if this user is a Telegram Premium user."""
    created_at: Mapped[datetime] = mapped_column(DateTime, nullable=False)
    """Date and time of the user's registration in the bot."""
