from stock_scanner.core.events.aggregate_event import AggregateEvent


class MarketDataWorker:

    def __init__(
            self,
            state_manager, 
            scanner_result_manager,
    ):
        self.state_manager = state_manager
        self.scanner_result_manager = scanner_result_manager

    async def handle_aggregate(
        self,
        event: AggregateEvent
    ):

        self.state_manager.update(
            symbol=event.symbol,
            price=event.close,
            minute_volume=event.volume,
            day_volume=event.accumulated_volume
        )

        result = self.scanner_result_manager.get_or_create(
            event.symbol
        )

        result.price = event.close

        result.day_volume = event.accumulated_volume