from dataclasses import dataclass


@dataclass(slots=True)
class StockMetadata:

    symbol: str

    market_cap: float | None = None

    shares_outstanding: int | None = None

    free_float: int | None = None
    
    free_float_percent: float | None = None

    avg_daily_volume: float | None = None

    adv_20: float | None = None

    adv_50: float | None = None

    adv_90: float | None = None