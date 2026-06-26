from stock_scanner.domain.market.entities.scanner_result import (
    ScannerResult,
)


class ScannerResultManager:

    def __init__(self):

        self._results = {}

    def get(
        self,
        symbol: str,
    ) -> ScannerResult | None:

        return self._results.get(symbol)

    def add(
        self,
        result: ScannerResult,
    ):

        self._results[result.symbol] = result

    def get_or_create(
        self,
        symbol: str,
    ) -> ScannerResult:

        result = self.get(symbol)

        if result is None:

            result = ScannerResult(
                symbol=symbol,
            )

            self.add(result)

        return result

    def all(self):

        return self._results.values()

    def count(self):

        return len(self._results)