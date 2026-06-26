from dataclasses import dataclass
from datetime import datetime


@dataclass(slots=True)
class SymbolState:
    symbol: str

    last_price: float = 0
    
    open_price: float = 0

    high: float = 0

    low: float = 0

    previous_close: float | None = None

    minute_volume: int = 0

    day_volume: int = 0

    updated_at: datetime | None = None