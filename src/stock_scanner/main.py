import asyncio

from stock_scanner.application.state.symbol_state_manager import (
    SymbolStateManager,
)

from stock_scanner.core.config.settings import settings
from stock_scanner.core.events.aggregate_event import AggregateEvent
from stock_scanner.core.events.event_bus import EventBus
from stock_scanner.core.logging.logger import setup_logger

from stock_scanner.infrastructure.websocket.polygon.client import (
    PolygonClient,
)

from stock_scanner.scanners.unusual_volume.candidate_scanner import (
    CandidateScanner,
)

from stock_scanner.scanners.unusual_volume.volume_scanner import (
    VolumeScanner,
)

from stock_scanner.workers.market_data_worker import (
    MarketDataWorker,
)

from stock_scanner.workers.scanner_worker import (
    ScannerWorker,
)

from stock_scanner.application.metadata.metadata_manager import (
    MetadataManager
)

from stock_scanner.application.metadata.metadata_loader import (
    MetadataLoader
)

from stock_scanner.infrastructure.external.polygon import (
    PolygonAPI
)

from stock_scanner.workers.metadata_worker import (
    MetadataWorker
)

from stock_scanner.scanners.rvol.rvol_scanner import (
    RVOLScanner
)

from stock_scanner.application.float.float_manager import (
    FloatManager
)

from stock_scanner.application.float.float_loader import (
    FloatLoader
)

from stock_scanner.workers.float_worker import (
    FloatWorker
)

from stock_scanner.application.scanner.scanner_result_manager import (
    ScannerResultManager,
)

from stock_scanner.application.previous_close.previous_close_manager import (
    PreviousCloseManager,
)

from stock_scanner.application.previous_close.previous_close_loader import (
    PreviousCloseLoader,
)

logger = setup_logger()


async def monitor(
    state_manager: SymbolStateManager,
    candidate_scanner: CandidateScanner,
    metadata_manager: MetadataManager,
    float_manager: FloatManager,
    scanner_result_manager: ScannerResultManager,
):

    while True:

        print(
            f"\nTracked symbols: {state_manager.count()}"
        )

        print(
            f"Candidates: {len(candidate_scanner.candidates)}"
        )

        print(
            f"Float database: "
            f"{float_manager.count():,}"
        )

        print(
            f"Scanner Results: "
            f"{scanner_result_manager.count()}"
        )

        nvda = state_manager.get("NVDA")

        if nvda:

            print(
                f"NVDA | "
                f"Price={nvda.last_price} | "
                f"DayVol={nvda.day_volume:,}"
            )
        
        print(
            f"Metadata loaded: "
            f"{metadata_manager.count()}"
        )

        await asyncio.sleep(10)


async def main():

    logger.info("Starting Scanner Platform")

    # -------------------------------------------------
    # Core
    # -------------------------------------------------

    event_bus = EventBus()

    state_manager = SymbolStateManager()

    metadata_manager = MetadataManager()

    float_manager = FloatManager()

    scanner_result_manager = ScannerResultManager()

    previous_close_manager = PreviousCloseManager()

    
    polygon_api = PolygonAPI(
        settings.polygon_api_key
    )

    metadata_loader = MetadataLoader(
        polygon_api,
        metadata_manager,
        float_manager,
        scanner_result_manager,
    )

    float_loader = FloatLoader(
        polygon_api,
        float_manager
    )

    previous_close_loader = PreviousCloseLoader(
        polygon_api,
        previous_close_manager,
    )

    # -------------------------------------------------
    # Scanners
    # -------------------------------------------------

    volume_scanner = VolumeScanner(
        min_volume=50_000
    )

    candidate_scanner = CandidateScanner(
        min_price=1,
        min_day_volume=500_000,
    )
    
    rvol_scanner = RVOLScanner(
        metadata_manager=metadata_manager,
        scanner_result_manager=scanner_result_manager,
        min_rvol=2.0
    )

    
    # -------------------------------------------------
    # Workers
    # -------------------------------------------------

    market_worker = MarketDataWorker(
        state_manager,
        scanner_result_manager,
        previous_close_manager,
    )

    scanner_worker = ScannerWorker(
        scanners=[
            volume_scanner,
            candidate_scanner,
            rvol_scanner,
        ]
    )

    metadata_worker = MetadataWorker(
        candidate_scanner,
        metadata_manager,
        metadata_loader,
        previous_close_manager,
        previous_close_loader,
    )

    float_worker = FloatWorker(
        float_loader
    )

    polygon = PolygonClient(
        settings.polygon_api_key,
        event_bus,
    )

    # -------------------------------------------------
    # Event Subscriptions
    # -------------------------------------------------

    event_bus.subscribe(
        AggregateEvent,
        market_worker.handle_aggregate,
    )

    event_bus.subscribe(
        AggregateEvent,
        scanner_worker.handle_aggregate,
    )

    # -------------------------------------------------
    # Background Tasks
    # -------------------------------------------------
    tasks = [

        asyncio.create_task(
            event_bus.run()
        ),

        asyncio.create_task(
            polygon.connect()
        ),

        asyncio.create_task(
            monitor(
                state_manager,
                candidate_scanner,
                metadata_manager,
                float_manager,
                scanner_result_manager,
            )
        ),

        asyncio.create_task(
            metadata_worker.run()
        ),

        asyncio.create_task(
            float_worker.run()
        ),
    ]
    # -------------------------------------------------
    # Keep Alive
    # -------------------------------------------------

    try:

        while True:
            await asyncio.sleep(1)

    except asyncio.CancelledError:

        logger.info(
            "Application cancelled"
        )

    finally:

        logger.info(
            "Application stopped"
        )


if __name__ == "__main__":

    try:
        asyncio.run(main())

    except KeyboardInterrupt:
        logger.info(
            "Shutdown requested"
        )