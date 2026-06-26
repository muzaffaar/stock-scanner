from stock_scanner.domain.market.entities.previous_close import (
    PreviousClose
)


class PreviousCloseManager:

    def __init__(self):

        self._data = {}

    def add(
        self,
        previous_close: PreviousClose
    ):

        self._data[
            previous_close.symbol
        ] = previous_close

    def get(
        self,
        symbol: str
    ):

        return self._data.get(symbol)