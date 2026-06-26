class RVOLService:

    @staticmethod
    def calculate(
        current_volume: float,
        average_volume: float
    ) -> float:

        if average_volume <= 0:
            return 0

        return (
            current_volume
            /
            average_volume
        )