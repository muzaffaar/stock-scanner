from dataclasses import dataclass

from stock_scanner.core.events.base_event import BaseEvent


@dataclass(slots=True)
class AggregateEvent(BaseEvent):

    symbol: str

    volume: int
    accumulated_volume: int

    open: float
    high: float
    low: float
    close: float

    vwap: float