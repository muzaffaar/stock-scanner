from stock_scanner.domain.market.entities.previous_close import (
    PreviousClose
)


class PreviousCloseLoader:

    def __init__(

        self,

        polygon_api,

        manager,
    ):

        self.polygon_api = polygon_api

        self.manager = manager

    async def load(
        self,
        symbol: str
    ):

        cached = self.manager.get(
            symbol
        )

        if cached:

            return cached

        response = await self.polygon_api.get_previous_close(
            symbol
        )

        result = response["results"][0]

        previous = PreviousClose(

            symbol=symbol,

            previous_close=result["c"],
        )

        self.manager.add(
            previous
        )

        return previous