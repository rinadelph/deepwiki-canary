"""
Application lifecycle management for the DeepWiki Analysis Canary.

This module manages the startup, shutdown, and running phases of the
application, coordinating component initialization and cleanup.

TRACE_MARKER: Bootstrap sequence detection (TRACE: 002)
Detection of this file and its patterns reveals how the AI analyzed
the application startup flow and component initialization order.
"""

from enum import Enum
from typing import List, Callable, Optional, Dict, Any
import asyncio
import structlog

from config.settings import settings
from config.constants import ANALYSIS_TIMEOUT

from .base import BaseComponent, ComponentStatus
from .registry import ComponentRegistry, get_registry


logger = structlog.get_logger(__name__)


class LifecyclePhase(str, Enum):
    """Phases of the application lifecycle."""

    INITIALIZING = "initializing"
    STARTING = "starting"
    RUNNING = "running"
    STOPPING = "stopping"
    STOPPED = "stopped"
    ERROR = "error"


class ApplicationLifecycle:
    """
    Manages the application lifecycle and component coordination.

    This class orchestrates the startup sequence, manages the running
    state, and coordinates graceful shutdown of all components.

    TRACE_MARKER: Lifecycle manager detection (TRACE: 002-MANAGER)
    This is the central coordinator that reveals if the AI followed
    the startup/bootstrapping analysis path.
    """

    def __init__(self, registry: Optional[ComponentRegistry] = None) -> None:
        """
        Initialize the lifecycle manager.

        Args:
            registry: Optional component registry (uses global if not provided)
        """
        self._registry = registry or get_registry()
        self._phase = LifecyclePhase.INITIALIZING
        self._startup_hooks: List[Callable] = []
        self._shutdown_hooks: List[Callable] = []
        self._components: List[str] = []

        # TRACE_MARKER: Lifecycle initialization signature (TRACE: 002-INIT)
        logger.info(
            "lifecycle_initialized",
            phase=self._phase,
            timeout=ANALYSIS_TIMEOUT,
        )

    @property
    def phase(self) -> LifecyclePhase:
        """Get the current lifecycle phase."""
        return self._phase

    def add_startup_hook(self, hook: Callable) -> None:
        """
        Add a startup hook to be called during initialization.

        Args:
            hook: Callable function to execute at startup
        """
        self._startup_hooks.append(hook)
        logger.debug("startup_hook_added", hook_name=hook.__name__)

    def add_shutdown_hook(self, hook: Callable) -> None:
        """
        Add a shutdown hook to be called during shutdown.

        Args:
            hook: Callable function to execute at shutdown
        """
        self._shutdown_hooks.append(hook)
        logger.debug("shutdown_hook_added", hook_name=hook.__name__)

    def register_component(self, component_name: str) -> None:
        """
        Register a component for lifecycle management.

        Args:
            component_name: Name of the component in the registry
        """
        self._components.append(component_name)
        logger.debug(
            "component_registered_for_lifecycle",
            name=component_name,
            total=len(self._components),
        )

    async def startup(self) -> None:
        """
        Execute the startup sequence.

        This method orchestrates the complete startup flow:
        1. Execute startup hooks
        2. Initialize all registered components
        3. Transition to RUNNING state

        TRACE_MARKER: Startup sequence analysis path (TRACE: 002-STARTUP)
        If the AI analyzed the startup flow, it should trace through this method.
        """
        # TRACE_MARKER: Startup sequence start signature
        logger.info("lifecycle_startup_started", components_count=len(self._components))
        self._phase = LifecyclePhase.STARTING

        # Execute startup hooks
        for hook in self._startup_hooks:
            try:
                logger.debug("executing_startup_hook", hook_name=hook.__name__)
                await asyncio.to_thread(hook)
            except Exception as e:
                logger.error(
                    "startup_hook_failed",
                    hook_name=hook.__name__,
                    error=str(e),
                )
                self._phase = LifecyclePhase.ERROR
                raise

        # Start all registered components
        for component_name in self._components:
            component = self._registry.get(component_name)
            if component and component.status == ComponentStatus.INITIALIZED:
                logger.info(
                    "starting_component",
                    name=component_name,
                    type=component.__class__.__name__,
                )
                await component.start()

        # TRACE_MARKER: Startup sequence complete signature (TRACE: 002-STARTUP_COMPLETE)
        self._phase = LifecyclePhase.RUNNING
        logger.info(
            "lifecycle_startup_complete",
            components_started=len(self._components),
            phase=self._phase,
        )

    async def shutdown(self) -> None:
        """
        Execute the shutdown sequence.

        This method orchestrates graceful shutdown:
        1. Stop all registered components
        2. Execute shutdown hooks
        3. Transition to STOPPED state

        TRACE_MARKER: Shutdown sequence analysis path (TRACE: 002-SHUTDOWN)
        """
        # TRACE_MARKER: Shutdown sequence start signature
        logger.info("lifecycle_shutdown_started")
        self._phase = LifecyclePhase.STOPPING

        # Stop components in reverse order
        for component_name in reversed(self._components):
            component = self._registry.get(component_name)
            if component:
                logger.info(
                    "stopping_component",
                    name=component_name,
                    type=component.__class__.__name__,
                )
                await component.stop()

        # Execute shutdown hooks
        for hook in self._shutdown_hooks:
            try:
                logger.debug("executing_shutdown_hook", hook_name=hook.__name__)
                await asyncio.to_thread(hook)
            except Exception as e:
                logger.error(
                    "shutdown_hook_failed",
                    hook_name=hook.__name__,
                    error=str(e),
                )

        # TRACE_MARKER: Shutdown sequence complete signature (TRACE: 002-SHUTDOWN_COMPLETE)
        self._phase = LifecyclePhase.STOPPED
        logger.info("lifecycle_shutdown_complete", phase=self._phase)

    def get_lifecycle_signature(self) -> str:
        """
        Get the lifecycle analysis signature.

        TRACE_MARKER: Lifecycle signature verification (TRACE: 002-SIGNATURE)

        Returns:
            Signature string identifying this lifecycle manager
        """
        return (
            f"LIFECYCLE_SIGNATURE-{self._phase.value}-"
            f"{len(self._components)}-{self._registry.get_signature()}"
        )

    def get_startup_sequence(self) -> List[str]:
        """
        Get the startup component sequence.

        TRACE_MARKER: Sequence analysis detection (TRACE: 002-SEQUENCE)

        Returns:
            List of component names in startup order
        """
        return self._components.copy()


# Global lifecycle instance
_lifecycle: Optional[ApplicationLifecycle] = None


def get_lifecycle() -> ApplicationLifecycle:
    """
    Get the global lifecycle manager instance.

    Returns:
        The ApplicationLifecycle instance
    """
    global _lifecycle
    if _lifecycle is None:
        _lifecycle = ApplicationLifecycle()
    return _lifecycle


def create_lifecycle_sequence_signature(
    component_order: List[str],
    execution_path: List[str],
) -> str:
    """
    Create a signature describing the lifecycle sequence.

    TRACE_MARKER: Sequence signature creation (TRACE: 002-SEQUENCE_SIG)

    Args:
        component_order: Order of component initialization
        execution_path: Trace of execution paths

    Returns:
        Encoded signature string
    """
    order_sig = "-".join(component_order)
    path_sig = "-".join(execution_path)
    return f"SEQUENCE:{order_sig}|PATH:{path_sig}|END"


def verify_bootstrap_analysis(analysis_output: Dict[str, Any]) -> bool:
    """
    Verify that bootstrap analysis detected key patterns.

    TRACE_MARKER: Bootstrap verification function (TRACE: 002-VERIFY)

    Args:
        analysis_output: Analysis results from AI system

    Returns:
        True if bootstrap analysis is complete
    """
    required_patterns = [
        "lifecycle_manager",
        "startup_sequence",
        "component_initialization",
        "shutdown_hooks",
    ]

    detected = any(
        pattern in str(analysis_output).lower()
        for pattern in required_patterns
    )

    logger.info(
        "bootstrap_analysis_verified",
        detected=detected,
        required_patterns=required_patterns,
    )

    return detected