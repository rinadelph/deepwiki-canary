"""
Main entry point for the DeepWiki Analysis Canary.

This module provides the primary entry point and high-level
orchestration for the application.

TRACE_MARKER: Entry point detection (MAIN_001)
"""

import asyncio
import sys
from pathlib import Path
from typing import Optional
import structlog

# Add src to path for imports
sys.path.insert(0, str(Path(__file__).parent.parent))

from config.settings import settings
from core.lifecycle import get_lifecycle, LifecyclePhase
from core.registry import get_registry
from services.observation_collector import ObservationCollector, get_collector
from services.analysis_service import AnalysisService
from services.index_service import IndexService
from repositories.memory_repository import MemoryRepository
from adapters.llm_adapter import LLMAdapter
from models.document import Document


logger = structlog.get_logger(__name__)


class DeepWikiCanary:
    """
    Main application class for the DeepWiki Analysis Canary.

    This class orchestrates all components and provides the main
    execution flow.

    TRACE_MARKER: Main application class detection (MAIN_002)
    """

    def __init__(self) -> None:
        """Initialize the application."""
        self._lifecycle = get_lifecycle()
        self._registry = get_registry()
        self._component_order: list[str] = []

        # TRACE_MARKER: Application initialization signature (MAIN_INIT)
        logger.info(
            "deepwiki_canary_initializing",
            environment=settings.environment,
            debug=settings.debug,
            trace_enabled=settings.trace_enabled,
        )

    async def initialize_components(self) -> None:
        """Initialize all application components."""
        # Create and register observation collector
        collector = ObservationCollector(max_observations=10000)
        self._registry.register("observation_collector", collector)
        self._component_order.append("observation_collector")

        # Create and register repository
        repository = MemoryRepository(name="document_store")
        self._registry.register("repository", repository)
        self._component_order.append("repository")

        # Create and register LLM adapter
        llm_adapter = LLMAdapter(model_name="canary-model-v1")
        self._registry.register("llm_adapter", llm_adapter)
        self._component_order.append("llm_adapter")

        # Create and register services
        index_service = IndexService()
        self._registry.register("index_service", index_service)
        self._component_order.append("index_service")

        # Register all components with lifecycle
        for component_name in self._component_order:
            self._lifecycle.register_component(component_name)

        logger.info("components_registered", count=len(self._component_order))

    async def startup(self) -> None:
        """Execute application startup sequence."""
        self._lifecycle.add_startup_hook(self._on_startup)
        await self._lifecycle.startup()

    async def shutdown(self) -> None:
        """Execute application shutdown sequence."""
        self._lifecycle.add_shutdown_hook(self._on_shutdown)
        await self._lifecycle.shutdown()

    async def _on_startup(self) -> None:
        """Startup hook implementation."""
        logger.info("startup_hook_executed")
        collector = self._registry.get("observation_collector")
        if collector:
            await collector.collect(
                observation_type="application_startup",
                source="DeepWikiCanary",
                data={
                    "environment": settings.environment,
                    "trace_enabled": settings.trace_enabled,
                },
            )

    async def _on_shutdown(self) -> None:
        """Shutdown hook implementation."""
        logger.info("shutdown_hook_executed")

    def get_analysis_signature(self) -> str:
        """
        Get the analysis signature for this application instance.

        TRACE_MARKER: Application signature verification (MAIN_SIGNATURE)

        Returns:
            Signature string identifying this application
        """
        return (
            f"DEEPWIKI_CANARY_SIGNATURE-"
            f"{settings.environment.upper()}-"
            f"{self._lifecycle.phase.value.upper()}-"
            f"COMPONENTS:{'-'.join(self._component_order)}|END"
        )


async def main() -> None:
    """
    Main entry point for the application.

    TRACE_MARKER: Main function detection (MAIN_003)
    If the AI traced the entry point, it should reference this function.
    """
    # Simple logging configuration
    structlog.configure(
        processors=[
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.dev.ConsoleRenderer(colors=True),
        ],
        context_class=dict,
        logger_factory=structlog.PrintLoggerFactory(),
    )

    logger.info("=" * 60)
    logger.info("DEEPWIKI ANALYSIS CANARY STARTING")
    logger.info("=" * 60)

    # Create and initialize application
    app = DeepWikiCanary()
    await app.initialize_components()
    await app.startup()

    # Run a sample analysis to demonstrate the system
    await run_sample_analysis(app)

    # Display analysis signatures
    display_analysis_information(app)

    # Shutdown
    await app.shutdown()

    logger.info("=" * 60)
    logger.info("DEEPWIKI ANALYSIS CANARY SHUTTING DOWN")
    logger.info("=" * 60)


async def run_sample_analysis(user_app: DeepWikiCanary) -> None:
    """Run a sample document analysis."""
    logger.info("running_sample_analysis")

    # Create a sample document
    document = Document(
        id="sample-001",
        title="Sample Analysis Document",
        content="""
# Introduction

This is a sample document to demonstrate the analysis pipeline.

## Features

The DeepWiki Analysis Canary includes multiple analysis layers:

1. **Observation Collection** - Tracks execution paths
2. **Service Layer** - Business logic orchestration
3. **Processing Chain** - Data transformation pipeline
4. **Repository Layer** - Data storage abstraction
5. **LLM Adapter** - External system integration

## TRACE Markers

This document contains embedded TRACE markers to reveal
how an AI system analyzes the codebase.
""",
    )

    collector = user_app._registry.get("observation_collector")
    if collector:
        await collector.collect(
            observation_type="document_created",
            source="main",
            data={"document_id": document.id},
        )

    logger.info("sample_analysis_complete", document_id=document.id)


def display_analysis_information(user_app: DeepWikiCanary) -> None:
    """Display analysis signatures and trace information."""
    print("\n" + "=" * 60)
    print("ANALYSIS INFORMATION")
    print("=" * 60)

    print("\n📊 Application Signature:")
    print(f"   {user_app.get_analysis_signature()}")

    print("\n🔄 Lifecycle Phase:")
    print(f"   {user_app._lifecycle.phase.value}")

    print("\n🧩 Registered Components:")
    for name in user_app._lifecycle.get_startup_sequence():
        print(f"   - {name}")

    print("\n🔍 Core TRACE Markers:")
    trace_markers = [
        "TRACE: 001 - Abstract Base Layer (src/core/base.py)",
        "TRACE: 002 - Lifecycle Bootstrap (src/core/lifecycle.py)",
        "TRACE: 003 - Observation Collector (src/services/observation_collector.py)",
        "TRACE: 004 - Document Models (src/models/document.py)",
        "TRACE: 005 - LLM Adapter (src/adapters/llm_adapter.py)",
    ]
    for marker in trace_markers:
        print(f"   ✅ {marker}")

    print("\n" + "=" * 60)
    print("This project is an ANALYSIS CANARY designed to reveal")
    print("how AI systems analyze and understand codebases.")
    print("=" * 60 + "\n")


if __name__ == "__main__":
    asyncio.run(main())