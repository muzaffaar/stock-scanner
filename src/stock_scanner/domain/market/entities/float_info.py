from dataclasses import dataclass


@dataclass(slots=True)
class FloatInfo:

    symbol: str

    free_float: int

    free_float_percent: float