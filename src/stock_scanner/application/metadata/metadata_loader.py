from stock_scanner.domain.market.entities.stock_metadata import (
    StockMetadata
)


class MetadataLoader:

    def __init__(
        self,
        polygon_api,
        metadata_manager,
        float_manager,
        scanner_result_manager,
    ):

        self.polygon_api = polygon_api

        self.metadata_manager = metadata_manager

        self.float_manager = float_manager

        self.scanner_result_manager = scanner_result_manager

    async def load(
        self,
        symbol: str
    ):

        details = await self.polygon_api.get_ticker_details(
            symbol
        )

        history = await self.polygon_api.get_daily_history(
            symbol
        )

        float_info = self.float_manager.get(
            symbol
        )

        result = details["results"]

        volumes = [
            day["v"]
            for day in history["results"]
        ]

        adv = (
            sum(volumes)
            /
            len(volumes)
        )

        metadata = StockMetadata(

            symbol=result["ticker"],

            market_cap=result.get(
                "market_cap"
            ),

            shares_outstanding=result.get(
                "weighted_shares_outstanding"
            ),

            free_float=(
                float_info.free_float
                if float_info
                else None
            ),

            free_float_percent=(
                float_info.free_float_percent
                if float_info
                else None
            ),

            avg_daily_volume=adv,
        )

        self.metadata_manager.add(
            metadata
        )

        result = self.scanner_result_manager.get_or_create(
            symbol
        )

        result.adv20 = metadata.adv_20

        result.free_float = metadata.free_float

        result.market_cap = metadata.market_cap

        return metadata