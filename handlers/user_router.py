import re
import time

from aiogram import F, Router
from aiogram.types import Message
from aiogram.filters import Command

from . import localization as loc, keyboards as kb


router = Router()


@router.message(Command("start"))
async def start_handler(message: Message) -> None:
    """Handle /start command and send welcome message with keyboard."""
    await message.answer(
        text=loc.start_message(), reply_markup=kb.choice_keyboard(int(time.time()))
    )


@router.message(F.chat_shared)
async def chat_shared_handler(message: Message) -> None:
    """Handle shared chat and display chat information."""
    await message.answer(text=loc.chat_shared(message.chat_shared))


@router.message(F.user_shared)
async def user_shared_handler(message: Message) -> None:
    """Handle shared user and display user information."""
    await message.answer(text=loc.user_shared(message.user_shared))


@router.message(F.sticker)
async def sticker_handler(message: Message) -> None:
    """Handle sticker message and display sticker properties."""
    await message.answer(text=loc.sticker(message.sticker))


@router.message(F.animation)
async def animation_handler(message: Message) -> None:
    """Handle animation (GIF) message and display properties."""
    await message.answer(text=loc.animation(message.animation))


@router.message(F.video_note)
async def video_note_handler(message: Message) -> None:
    """Handle video note (round video) message and display properties."""
    await message.answer(text=loc.video_note(message.video_note))


@router.message(F.voice)
async def voice_handler(message: Message) -> None:
    """Handle voice message and display properties."""
    await message.answer(text=loc.voice(message.voice))


@router.message(F.photo)
async def photo_handler(message: Message) -> None:
    """Handle photo message and display all available sizes."""
    await message.answer(text=loc.photo(message.photo))


@router.message(F.video)
async def video_handler(message: Message) -> None:
    """Handle video message and display properties."""
    await message.answer(text=loc.video(message.video))


@router.message(F.document)
async def document_handler(message: Message) -> None:
    """Handle document (file) message and display properties."""
    await message.answer(text=loc.document(message.document))


@router.message(F.audio)
async def audio_handler(message: Message) -> None:
    """Handle audio message and display properties."""
    await message.answer(text=loc.audio(message.audio))


@router.message(F.contact)
async def contact_handler(message: Message) -> None:
    """Handle contact message and display contact information."""
    await message.answer(text=loc.contact(message.contact))


@router.message(F.location)
async def location_handler(message: Message) -> None:
    """Handle location message and display coordinates."""
    await message.answer(text=loc.location(message.location))


@router.message(F.venue)
async def venue_handler(message: Message) -> None:
    """Handle venue message and display venue information."""
    await message.answer(text=loc.venue(message.venue))


@router.message(F.poll)
async def poll_handler(message: Message) -> None:
    """Handle poll message and display poll information."""
    await message.answer(text=loc.poll(message.poll))


@router.message(F.dice)
async def dice_handler(message: Message) -> None:
    """Handle dice message and display emoji and value."""
    await message.answer(text=loc.dice(message.dice))


@router.message(F.paid_media)
async def paid_media_handler(message: Message) -> None:
    """Handle paid media message and display media information."""
    await message.answer(text=loc.paid_media(message.paid_media))


@router.message(F.story)
async def story_handler(message: Message) -> None:
    """Handle story message and display story information."""
    await message.answer(text=loc.story(message.story))


@router.message(F.game)
async def game_handler(message: Message) -> None:
    """Handle game message and display game information."""
    await message.answer(text=loc.game(message.game))


@router.message(F.invoice)
async def invoice_handler(message: Message) -> None:
    """Handle invoice message and display invoice details."""
    await message.answer(text=loc.invoice(message.invoice))


@router.message(F.giveaway)
async def giveaway_handler(message: Message) -> None:
    """Handle giveaway message and display giveaway information."""
    await message.answer(text=loc.giveaway(message.giveaway))


@router.message(
    F.entities.func(lambda entities: any(e.type == "custom_emoji" for e in entities))
)
async def custom_emoji_handler(message: Message) -> None:
    """Handle messages with custom emoji and display emoji information."""
    html_emoji = re.findall(r"<tg-emoji[^>]*>.*?</tg-emoji>", message.html_text)
    i = 0
    for entity in message.entities:
        if entity.type == "custom_emoji":
            await message.answer(text=loc.custom_emoji(html_emoji[i], entity))
            i += 1


@router.message()
async def message_handler(message: Message) -> None:
    """Handle all other messages and display full message information."""
    await message.answer(text=loc.any_message(message))
