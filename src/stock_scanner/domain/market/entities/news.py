from dataclasses import dataclass


@dataclass(slots=True)
class News:
    symbol: str
    headline: str
    published_at: str