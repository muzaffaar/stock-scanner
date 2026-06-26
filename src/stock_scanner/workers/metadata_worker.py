import asyncio


class MetadataWorker:

    def __init__(
        self,
        candidate_scanner,
        metadata_manager,
        metadata_loader,
        previous_close_manager,
        previous_close_loader,
    ):
        self.candidate_scanner = candidate_scanner
        self.metadata_manager = metadata_manager
        self.metadata_loader = metadata_loader
        self.previous_close_manager = previous_close_manager
        self.previous_close_loader = previous_close_loader

    async def run(self):

        while True:

            for symbol in list(
                self.candidate_scanner.candidates
            ):

                if (
                    self.metadata_manager.get(symbol)
                    is None
                ):

                    try:

                        metadata = (
                            await self.metadata_loader.load(
                                symbol
                            )
                        )

                        print(
                            f"METADATA LOADED | "
                            f"{symbol} | "
                            f"ADV={metadata.avg_daily_volume:,.0f}"
                        )

                    except Exception as e:

                        print(
                            f"METADATA ERROR | "
                            f"{symbol} | "
                            f"{e}"
                        )

                    await asyncio.sleep(
                        0.5
                    )

                if (
                    self.previous_close_manager.get(symbol)
                    is None
                ):
                    try:
                        await self.previous_close_loader.load(symbol)
                    except Exception as e:

                        print(
                            f"PREVIOUD CLOSE ERROR | "
                            f"{symbol} | "
                            f"{e}"
                        )
                    
                    await asyncio.sleep(
                        0.5
                    )

                    
            await asyncio.sleep(
                30
            )