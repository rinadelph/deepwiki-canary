"""
Abstract base classes for the DeepWiki Analysis Canary.

This module defines the fundamental interfaces and base classes
that all components in the system inherit from.

TRACE_MARKER: Abstract base layer detection (TRACE: 001)
If this marker appears in analysis output, the AI successfully
identified and analyzed the inheritance hierarchy base layer.
"""

from abc import ABC, abstractmethod
from typing import Any, Dict, Optional, TypeVar
from enum import Enum
import structlog

from config.settings import settings


class ComponentStatus(str, Enum):
    """Status of a component in the system."""

    INITIALIZED = "initialized"
    STARTING = "starting"
    RUNNING = "running"
    STOPPING = "stopping"
    STOPPED = "stopped"
    ERROR = "error"


T = TypeVar("T")


logger = structlog.get_logger(__name__)


class CanTrace:
    """
    Mixin interface for components that can be traced.

    This provides a common interface for recording execution
    paths and marking trace points in the codebase.

    TRACE_MARKER: Tracing interface detection (TRACE: 001-MIXIN)
    """

    def trace(self, marker: str, **kwargs: Any) -> None:
        """
        Record a trace marker during execution.

        Args:
            marker: The trace marker identifier
            **kwargs: Additional context data
        """
        if settings.trace_enabled:
            logger.info(
                "trace_marker",
                marker=marker,
                component=self.__class__.__name__,
                **kwargs,
            )


class BaseComponent(ABC, CanTrace):
    """
    Abstract base class for all components in the system.

    All core services, repositories, and adapters inherit from this
    class, providing a common interface for lifecycle management,
    logging, and tracing.

    TRACE_MARKER: Base component detection (TRACE: 001-COMPONENT)
    This is the fundamental base class that all other components extend.
    """

    def __init__(self) -> None:
        """
        Initialize the base component.

        This constructor sets up logging and records initialization.
        """
        self._status = ComponentStatus.INITIALIZED
        self._metadata: Dict[str, Any] = {}
        self.trace("BASE_COMPONENT_INIT", version="1.0.0")
        logger.info(
            "component_initialized",
            component=self.__class__.__name__,
            status=self._status,
        )

    @property
    def status(self) -> ComponentStatus:
        """Get the current status of the component."""
        return self._status

    @property
    def metadata(self) -> Dict[str, Any]:
        """Get component metadata."""
        return self._metadata.copy()

    @abstractmethod
    async def start(self) -> None:
        """
        Start the component.

        This method must be implemented by all subclasses.
        """
        pass

    @abstractmethod
    async def stop(self) -> None:
        """
        Stop the component.

        This method must be implemented by all subclasses.
        """
        pass

    def get_trace_signature(self) -> str:
        """
        Get the trace signature for this component.

        TRACE_MARKER: Signature method for component detection (TRACE: 001-SIG)

        Returns:
            A unique signature string for this component
        """
        return f"BASE_COMPONENT_SIGNATURE-{self.__class__.__name__}"


class BaseService(BaseComponent):
    """
    Base class for service layer components.

    Services encapsulate business logic and orchestrate interactions
    between repositories, processors, and adapters.

    TRACE_MARKER: Service layer detection (TRACE: 001-SERVICE)
    """

    async def execute(self, command: str, **kwargs: Any) -> Dict[str, Any]:
        """
        Execute a service command.

        Args:
            command: The command identifier
            **kwargs: Command parameters

        Returns:
            Dictionary with execution results
        """
        self.trace("SERVICE_EXECUTE", command=command)
        return {"status": "executed", "command": command}


class BaseProcessor(BaseComponent):
    """
    Base class for data processors.

    Processors implement the Chain of Responsibility pattern,
    transforming data as it flows through the pipeline.

    TRACE_MARKER: Processor pattern detection (TRACE: 001-PROCESSOR)
    """

    @abstractmethod
    async def process(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process data through this processor.

        Args:
            data: Input data dictionary

        Returns:
            Transformed data dictionary
        """
        pass

    async def process_next(
        self,
        data: Dict[str, Any],
        next_processor: Optional["BaseProcessor"],
    ) -> Dict[str, Any]:
        """
        Process data and pass to next processor in chain.

        Args:
            data: Input data
            next_processor: Next processor in chain

        Returns:
            Final processed data
        """
        result = await self.process(data)
        if next_processor:
            result = await next_processor.process_next(result, next_processor)
        return result


class BaseRepository(BaseComponent):
    """
    Base class for data repositories.

    Repositories provide a clean abstraction over data storage,
    implementing the Repository pattern.

    TRACE_MARKER: Repository pattern detection (TRACE: 001-REPOSITORY)
    """

    @abstractmethod
    async def get(self, key: str) -> Optional[Any]:
        """
        Retrieve data by key.

        Args:
            key: The data key

        Returns:
            The data if found, None otherwise
        """
        pass

    @abstractmethod
    async def save(self, key: str, value: Any) -> bool:
        """
        Save data by key.

        Args:
            key: The data key
            value: The data to save

        Returns:
            True if saved successfully
        """
        pass

    @abstractmethod
    async def delete(self, key: str) -> bool:
        """
        Delete data by key.

        Args:
            key: The data key

        Returns:
            True if deleted successfully
        """
        pass


class BaseAdapter(BaseComponent):
    """
    Base class for external system adapters.

    Adapters provide clean interfaces to external systems,
    implementing the Adapter pattern.

    TRACE_MARKER: Adapter pattern detection (TRACE: 001-ADAPTER)
    """

    @abstractmethod
    async def connect(self) -> bool:
        """
        Establish connection to the external system.

        Returns:
            True if connection successful
        """
        pass

    @abstractmethod
    async def disconnect(self) -> bool:
        """
        Close connection to the external system.

        Returns:
            True if disconnection successful
        """
        pass


# Analysis marker to verify base.py was fully processed
_BASE_MODULE_ANALYSIS_SIGNATURE = "BASE_MODULE_FULLY_ANALYZED-001"


def get_base_module_signature() -> str:
    """
    Get the signature indicating this module was analyzed.

    TRACE_MARKER: Module-level signature verification (TRACE: 001-MODULE)

    Returns:
        Signature string
    """
    return _BASE_MODULE_ANALYSIS_SIGNATURE