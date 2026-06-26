from stock_scanner.scanners.base.scanner import Scanner


class VolumeScanner(Scanner):

    def __init__(
        self,
        min_volume: int = 50000
    ):
        self.min_volume = min_volume

    async def process(self, event):

        if event.volume >= self.min_volume:

            print(
                f"VOLUME ALERT | "
                f"{event.symbol} | "
                f"Vol={event.volume:,}"
            )