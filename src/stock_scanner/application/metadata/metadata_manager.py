from stock_scanner.domain.market.entities.stock_metadata import (
    StockMetadata
)


class MetadataManager:

    def __init__(self):

        self._data = {}

    def add(
        self,
        metadata: StockMetadata
    ):

        self._data[
            metadata.symbol
        ] = metadata

    def get(
        self,
        symbol: str
    ):

        return self._data.get(
            symbol
        )

    def count(self):

        return len(
            self._data
        )