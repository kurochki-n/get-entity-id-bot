import re
import html
from typing import Any

from aiogram.types import (
    Animation,
    Audio,
    ChatShared,
    Contact,
    Dice,
    Document,
    Location,
    MessageEntity,
    PhotoSize,
    Poll,
    SharedUser,
    Sticker,
    Venue,
    Video,
    VideoNote,
    Voice,
    PaidMediaInfo,
    Story,
    Game,
    Invoice,
    Giveaway,
)


def _format_value(data: dict[str, Any], indent: int = 0) -> str:
    """
    Recursively format dictionary or list data into indented HTML string.

    Args:
        data: Dictionary or list to format.
        indent: Current indentation level (default: 0).

    Returns:
        HTML-formatted string with nested structure.
    """
    lines = []
    prefix = "\u00a0" * 4 * indent
    if isinstance(data, dict):
        for key, value in data.items():
            if value is None:
                continue
            if isinstance(value, (dict, list)):
                lines.append(f"{prefix}{key}:")
                lines.append(_format_value(value, indent + 1))
            else:
                lines.append(f"{prefix}{key}: <code>{value}</code>")
    elif isinstance(data, list):
        for item in data:
            if isinstance(item, (dict, list)):
                lines.append(_format_value(item, indent))
            else:
                lines.append(f"{prefix}<code>{item}</code>")
    return "\n".join(lines)


def start_message() -> str:
    """Return the bot's start/welcome message."""
    return (
        "<b>Бот поможет узнать ID любого объекта в Telegram.</b>\n\n"
        "Чтобы узнать ID пользователя, бота, группы или канала, нажмите соответствующую кнопку.\n\n"
        "Чтобы узнать ID другого объекта, отправьте его в чат. Например, это может быть стикер или премиум эмодзи."
    )


def chat_shared(chat: ChatShared) -> str:
    """Format ChatShared object into HTML string with chat ID."""
    return f"<b>ChatShared</b>\n\nchat_id: <code>{chat.chat_id}</code>"


def user_shared(user: SharedUser) -> str:
    """Format SharedUser object into HTML string with user ID."""
    return f"<b>SharedUser</b>\n\nuser_id: <code>{user.user_id}</code>"


def sticker(stick: Sticker) -> str:
    """Format Sticker object into HTML string with all properties."""
    return "<b>Sticker</b>\n\n" + _format_value(stick.model_dump())


def animation(anim: Animation) -> str:
    """Format Animation object into HTML string with all properties."""
    return "<b>Animation</b>\n\n" + _format_value(anim.model_dump())


def video_note(vn: VideoNote) -> str:
    """Format VideoNote object into HTML string with all properties."""
    return "<b>VideoNote</b>\n\n" + _format_value(vn.model_dump())


def voice(v: Voice) -> str:
    """Format Voice object into HTML string with all properties."""
    return "<b>Voice</b>\n\n" + _format_value(v.model_dump())


def photo(photos: list[PhotoSize]) -> str:
    """Format list of PhotoSize objects into HTML string with all properties."""
    return "<b>PhotoSize</b>\n\n" + "\n\n".join(
        _format_value(p.model_dump()) for p in photos
    )


def video(vid: Video) -> str:
    """Format Video object into HTML string with all properties."""
    return "<b>Video</b>\n\n" + _format_value(vid.model_dump())


def document(doc: Document) -> str:
    """Format Document object into HTML string with all properties."""
    return "<b>Document</b>\n\n" + _format_value(doc.model_dump())


def audio(a: Audio) -> str:
    """Format Audio object into HTML string with all properties."""
    return "<b>Audio</b>\n\n" + _format_value(a.model_dump())


def contact(c: Contact) -> str:
    """Format Contact object into HTML string with all properties."""
    return "<b>Contact</b>\n\n" + _format_value(c.model_dump())


def location(loc: Location) -> str:
    """Format Location object into HTML string with coordinates."""
    return "<b>Location</b>\n\n" + _format_value(loc.model_dump())


def venue(v: Venue) -> str:
    """Format Venue object into HTML string with all properties."""
    return "<b>Venue</b>\n\n" + _format_value(v.model_dump())


def poll(p: Poll) -> str:
    """Format Poll object into HTML string with all properties."""
    return "<b>Poll</b>\n\n" + _format_value(p.model_dump())


def dice(d: Dice) -> str:
    """Format Dice object into HTML string with emoji and value."""
    return "<b>Dice</b>\n\n" + _format_value(d.model_dump())


def paid_media(pm: PaidMediaInfo) -> str:
    """Format PaidMediaInfo object into HTML string with all properties."""
    return "<b>PaidMediaInfo</b>\n\n" + _format_value(pm.model_dump())


def story(s: Story) -> str:
    """Format Story object into HTML string with all properties."""
    return "<b>Story</b>\n\n" + _format_value(s.model_dump())


def game(g: Game) -> str:
    """Format Game object into HTML string with all properties."""
    return "<b>Game</b>\n\n" + _format_value(g.model_dump())


def invoice(i: Invoice) -> str:
    """Format Invoice object into HTML string with all properties."""
    return "<b>Invoice</b>\n\n" + _format_value(i.model_dump())


def giveaway(g: Giveaway) -> str:
    """Format Giveaway object into HTML string with all properties."""
    return "<b>Giveaway</b>\n\n" + _format_value(g.model_dump())


def any_message(msg: Any) -> str:
    """Format any Message object into HTML string with all properties."""
    return "<b>Message</b>\n\n" + _format_value(msg.model_dump())


def custom_emoji(html_emoji: str, entity: MessageEntity) -> str:
    """
    Format custom emoji entity into HTML string with emoji and entity data.

    Args:
        html_emoji: HTML-formatted emoji string.
        entity: MessageEntity object containing emoji metadata.

    Returns:
        HTML-formatted string with emoji, entity properties, and HTML text.
    """
    base_emoji = re.search(r">([^<]+)<", html_emoji).group(1)
    return (
        f"<b>MessageEntity (custom_emoji)</b>\n\nemoji: <code>{base_emoji}</code>\n"
        + _format_value(entity.model_dump())
        + f"\nhtml_text: <code>{html.escape(html_emoji)}</code>"
    )
