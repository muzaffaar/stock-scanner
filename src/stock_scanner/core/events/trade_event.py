from dataclasses import dataclass
from datetime import datetime

from stock_scanner.core.events.base_event import BaseEvent


@dataclass(slots=True)
class TradeEvent(BaseEvent):

    symbol: str
    price: float
    size: int