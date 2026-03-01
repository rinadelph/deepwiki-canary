"""
Base processor definition for the processing chain.

This module defines the abstract base class for all processors
in the chain of responsibility pattern.
"""

from typing import Dict, Any, Optional
import structlog

from core.base import BaseProcessor


logger = structlog.get_logger(__name__)


class BaseTextProcessor(BaseProcessor):
    """
    Base class for text processing operations.

    All processors in the chain inherit from this class.

    TRACE_MARKER: Processor base class detection (PROCESSOR_001)
    """

    def __init__(self, next_processor: Optional["BaseTextProcessor"] = None) -> None:
        """
        Initialize the processor.

        Args:
            next_processor: Next processor in the chain
        """
        super().__init__()
        self._next_processor = next_processor
        logger.debug(
            "processor_initialized",
            processor=self.__class__.__name__,
            has_next=next_processor is not None,
        )

    async def process(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Process data and optionally pass to next processor.

        Args:
            data: Input data

        Returns:
            Processed data
        """
        # Process this step
        result = await self.process_impl(data)

        # Pass to next processor if exists
        if self._next_processor:
            result = await self._next_processor.process(result)

        return result

    async def process_impl(self, data: Dict[str, Any]) -> Dict[str, Any]:
        """
        Implementation-specific processing logic.

        Args:
            data: Input data

        Returns:
            Processed data
        """
        raise NotImplementedError

    def get_processor_signature(self) -> str:
        """
        Get the processor signature.

        Returns:
            Signature string
        """
        next_name = self._next_processor.__class__.__name__ if self._next_processor else "NONE"
        return f"PROCESSOR_{self.__class__.__name__}_NEXT_{next_name}"