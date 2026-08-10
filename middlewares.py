import os
from typing import Callable, Dict, Any, Awaitable
from aiogram import BaseMiddleware
from aiogram.types import Message, TelegramObject

class AuthMiddleware(BaseMiddleware):
    def __init__(self):
        super().__init__()
        allowed_users_env = os.getenv("ALLOWED_USERS", "")
        self.allowed_users = [u.strip().lstrip('@') for u in allowed_users_env.split(",") if u.strip()]

    async def __call__(
        self,
        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
        event: Message,
        data: Dict[str, Any]
    ) -> Any:
        if not isinstance(event, Message):
            return await handler(event, data)
            
        user = event.from_user
        if not user or not user.username:
            return # Ignore if no username

        if user.username not in self.allowed_users:
            await event.answer("You are not authorized to use this bot.")
            return

        return await handler(event, data)
