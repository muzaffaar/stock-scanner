import json
import websockets

from stock_scanner.infrastructure.websocket.polygon.parser import PolygonParser


class PolygonClient:

    def __init__(
        self,
        api_key,
        event_bus
    ):
        self.api_key = api_key
        self.event_bus = event_bus

        self.url = (
            "wss://delayed.massive.com/stocks"
        )
    
    async def connect(self):
        self.ws = await websockets.connect(
            self.url
        )

        print("Connected")
    
        await self.ws.send(
            json.dumps(
                {
                    "action": "auth",
                    "params": self.api_key
                }
            )
        )

        print("Authenticated")

        await self.ws.send(
            json.dumps(
                {
                    "action": "subscribe",
                    "params": "AM.*"
                }
            )
        )

        print("Subscribed")

        while True:
            raw = await self.ws.recv()

            messages = json.loads(raw)

            for msg in messages:

                if msg.get("ev") != "AM":
                    continue

                event = PolygonParser.parse_aggregate(
                    msg
                )

                await self.event_bus.publish(
                    event
                )