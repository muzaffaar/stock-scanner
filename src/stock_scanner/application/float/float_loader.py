from stock_scanner.domain.market.entities.float_info import (
    FloatInfo
)


class FloatLoader:

    def __init__(
        self,
        polygon_api,
        float_manager
    ):

        self.polygon_api = polygon_api

        self.float_manager = float_manager

    async def load_all(self):

        next_url = None

        while True:

            page = await self.polygon_api.get_float_page(
                next_url
            )

            invalid_rows = 0

            for row in page["results"]:

                symbol = row.get("ticker")

                if not symbol:
                    invalid_rows += 1
                    continue

                self.float_manager.add(
                    FloatInfo(
                        symbol=symbol,
                        free_float=row["free_float"],
                        free_float_percent=row["free_float_percent"],
                    )
                )

            print(
                f"Loaded {self.float_manager.count():,} floats "
                f"(skipped {invalid_rows} invalid rows)"
            )

            next_url = page.get(
                "next_url"
            )

            if next_url is None:
                break

            next_url += (
                f"&apiKey={self.polygon_api.api_key}"
            )