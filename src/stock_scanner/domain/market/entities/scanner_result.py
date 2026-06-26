from dataclasses import dataclass
from datetime import datetime


@dataclass(slots=True)
class ScannerResult:

    symbol: str

    price: float | None = None

    day_volume: int | None = None

    adv20: float | None = None

    rvol: float | None = None

    free_float: int | None = None

    market_cap: float | None = None

    updated_at: datetime | None = None