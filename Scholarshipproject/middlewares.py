import time
import asyncio
from aiogram.dispatcher.middlewares.base import BaseMiddleware
from aiogram.types import TelegramObject, Message
from typing import Callable, Dict, Awaitable

class ThrottlingMiddleware(BaseMiddleware):
    def __init__(self, rate_limit: float = 5.0, notify_delay: float = 2.5):
        super().__init__()
        self.rate_limit = rate_limit
        self.notify_delay = notify_delay
        self.user_timestamps: Dict[int, float] = {}

    async def __call__(
        self,
        handler: Callable[[TelegramObject, Dict[str, any]], Awaitable[None]],
        event: TelegramObject,
        data: Dict[str, any]
    ) -> None:
        if not isinstance(event, Message):
            await handler(event, data)
            return

        user_id = event.from_user.id
        now = time.time()
        last_time = self.user_timestamps.get(user_id, 0)

        if now - last_time < self.rate_limit:
            remaining = int(self.rate_limit - (now - last_time))
            msg = await event.answer(f"⏳ Подождите {remaining} секунд.")
            await asyncio.sleep(self.notify_delay)
            await msg.delete()
            return

        self.user_timestamps[user_id] = now
        await handler(event, data)
