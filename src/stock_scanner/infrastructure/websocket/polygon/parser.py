from datetime import datetime

from stock_scanner.core.events.aggregate_event import AggregateEvent


class PolygonParser:

    @staticmethod
    def parse_aggregate(data: dict) -> AggregateEvent:

        return AggregateEvent(
            timestamp=datetime.now(),

            symbol=data["sym"],

            volume=data["v"],
            accumulated_volume=data["av"],

            open=data["o"],
            high=data["h"],
            low=data["l"],
            close=data["c"],

            vwap=data["vw"]
        )