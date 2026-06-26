from datetime import datetime

from stock_scanner.domain.market.entities.symbol_state import SymbolState


class SymbolStateManager:

    def __init__(self):
        self._symbols: dict[str, SymbolState] = {}

    def update(
        self,
        symbol: str,
        price: float,
        minute_volume: int,
        day_volume: int
    ):

        state = self._symbols.get(symbol)

        if state is None:
            state = SymbolState(symbol=symbol)
            self._symbols[symbol] = state

        state.last_price = price
        state.minute_volume = minute_volume
        state.day_volume = day_volume
        state.updated_at = datetime.utcnow()

    def get(self, symbol: str):
        return self._symbols.get(symbol)

    def count(self):
        return len(self._symbols)