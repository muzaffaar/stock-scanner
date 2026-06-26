from stock_scanner.domain.market.entities.float_info import (
    FloatInfo,
)


class FloatManager:

    def __init__(self):

        self._floats = {}

    def add(
        self,
        info: FloatInfo
    ):

        self._floats[
            info.symbol
        ] = info

    def get(
        self,
        symbol: str
    ):

        return self._floats.get(
            symbol
        )

    def count(self):

        return len(
            self._floats
        )