from dataclasses import dataclass


@dataclass(slots=True)
class PreviousClose:

    symbol: str

    previous_close: float