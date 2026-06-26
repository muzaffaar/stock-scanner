import asyncio
from collections import defaultdict
from typing import Callable, Any


class EventBus:

    def __init__(self):
        self._handlers = defaultdict(list)
        self._queue = asyncio.Queue()

    def subscribe(self, event_type, handler: Callable):
        self._handlers[event_type].append(handler)

    async def publish(self, event: Any):
        await self._queue.put(event)

    async def run(self):

        while True:

            event = await self._queue.get()

            handlers = self._handlers.get(type(event), [])

            for handler in handlers:
                await handler(event)

            self._queue.task_done()