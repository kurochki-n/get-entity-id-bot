from aiogram.types import KeyboardButton, KeyboardButtonRequestUser, KeyboardButtonRequestChat, ReplyKeyboardMarkup


def choice_keyboard(request_id: int) -> ReplyKeyboardMarkup:
    """
    Create a keyboard for selecting users, bots, groups, channels, and supergroups.

    Args:
        request_id: Base ID for request buttons (incremented for each button).

    Returns:
        ReplyKeyboardMarkup with buttons for selecting various entity types.
    """
    buttons = [
        [
            KeyboardButton(
                text="Выбрать пользователя",
                request_user=KeyboardButtonRequestUser(
                    request_id=request_id+1,
                    user_is_bot=False
                )
            ),
            KeyboardButton(
                text="Выбрать бота",
                request_user=KeyboardButtonRequestUser(
                    request_id=request_id+2,
                    user_is_bot=True
                )
            )
        ],
        [
            KeyboardButton(
                text="Выбрать группу",
                request_chat=KeyboardButtonRequestChat(
                    request_id=request_id+3,
                    chat_is_channel=False,
                    chat_is_forum=False
                )
            ),
            KeyboardButton(
                text="Выбрать канал",
                request_chat=KeyboardButtonRequestChat(
                    request_id=request_id+4,
                    chat_is_channel=True
                )
            )
        ],
        [KeyboardButton(
            text="Выбрать супергруппу",
            request_chat=KeyboardButtonRequestChat(
                request_id=request_id+5,
                chat_is_channel=False,
                chat_is_forum=True
            )
        )]
    ]
    return ReplyKeyboardMarkup(keyboard=buttons, resize_keyboard=True)
