from stock_scanner.scanners.base.scanner import Scanner


class CandidateScanner(Scanner):

    def __init__(
        self,
        min_price: float = 1.0,
        min_day_volume: int = 1_000_000
    ):
        self.min_price = min_price
        self.min_day_volume = min_day_volume

        self.candidates = set()

    async def process(self, event):

        if (
            event.close >= self.min_price
            and event.accumulated_volume >= self.min_day_volume
        ):

            if event.symbol not in self.candidates:

                self.candidates.add(
                    event.symbol
                )

                print(
                    f"CANDIDATE | "
                    f"{event.symbol} | "
                    f"Price={event.close:.2f} | "
                    f"DayVol={event.accumulated_volume:,.0f}"
                )