import aiohttp


class PolygonAPI:

    def __init__(
        self,
        api_key: str
    ):
        self.api_key = api_key

    async def get_ticker_details(
        self,
        symbol: str
    ):

        url = (
            f"https://api.polygon.io/v3/reference/tickers/"
            f"{symbol}"
            f"?apiKey={self.api_key}"
        )

        async with aiohttp.ClientSession() as session:

            async with session.get(url) as response:

                return await response.json()

    async def get_daily_history(
        self,
        symbol: str
    ):

        url = (
            f"https://api.polygon.io/v2/aggs/ticker/"
            f"{symbol}/range/1/day/"
            f"2026-05-01/2026-06-23"
            f"?adjusted=true"
            f"&sort=asc"
            f"&limit=500"
            f"&apiKey={self.api_key}"
        )

        async with aiohttp.ClientSession() as session:

            async with session.get(url) as response:

                return await response.json()
            
    async def get_float_page(
        self,
        url: str | None = None
    ):

        if url is None:

            url = (
                "https://api.polygon.io/stocks/vX/float"
                f"?apiKey={self.api_key}"
                "&limit=5000"
            )

        async with aiohttp.ClientSession() as session:

            async with session.get(url) as response:

                return await response.json()
    
    async def get_previous_close(
        self,
        symbol: str
    ):

        url = (
            f"https://api.polygon.io/v2/aggs/ticker/"
            f"{symbol}/prev"
            f"?adjusted=true"
            f"&apiKey={self.api_key}"
        )

        async with aiohttp.ClientSession() as session:

            async with session.get(url) as response:

                return await response.json()