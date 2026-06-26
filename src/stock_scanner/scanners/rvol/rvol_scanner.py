from stock_scanner.scanners.base.scanner import Scanner


class RVOLScanner(Scanner):

    def __init__(
        self,
        metadata_manager,
        scanner_result_manager,
        min_rvol: float = 2.0
    ):
        self.metadata_manager = metadata_manager
        self.scanner_result_manager = scanner_result_manager
        self.min_rvol = min_rvol
        self.alerted = set()

    async def process(self, event):

        metadata = self.metadata_manager.get(
            event.symbol
        )

        if metadata is None:
            return

        if metadata.avg_daily_volume is None:
            return

        rvol = (
            event.accumulated_volume
            /
            metadata.avg_daily_volume
        )

        result = self.scanner_result_manager.get_or_create(
            event.symbol
        )

        result.rvol = rvol

        if (
            rvol >= self.min_rvol
            and event.symbol not in self.alerted
        ):

            self.alerted.add(
                event.symbol
            )

            print(
                f"RVOL ALERT | "
                f"{event.symbol} | "
                f"Price={event.close:.2f} | "
                f"RVOL={rvol:.2f}"
            )