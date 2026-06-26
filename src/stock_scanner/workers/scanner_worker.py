from stock_scanner.core.events.aggregate_event import AggregateEvent


class ScannerWorker:

    def __init__(self, scanners):
        self.scanners = scanners

    async def handle_aggregate(
        self,
        event: AggregateEvent
    ):

        for scanner in self.scanners:
            await scanner.process(event)