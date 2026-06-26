from dataclasses import dataclass


@dataclass(slots=True)
class Stock:
    symbol: str
    float_shares: int | None = None
    market_cap: float | None = None