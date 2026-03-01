"""
Parser factory implementing the factory pattern.

This module provides a factory for creating parser instances
based on file type or format.
"""

from typing import Dict, Type
from enum import Enum
import structlog

from .markdown_parser import MarkdownParser


logger = structlog.get_logger(__name__)


class ParserType(str, Enum):
    """Types of parsers supported by the factory."""

    MARKDOWN = "markdown"
    PLAIN_TEXT = "plain_text"
    CODE = "code"


class ParserFactory:
    """
    Factory for creating parser instances.

    This class implements the Factory pattern, providing a centralized
    method for creating appropriate parser instances.

    TRACE_MARKER: Factory pattern detection (FACTORY_001)
    If the AI analyzed this pattern, it should identify the
    factory instantiation mechanism.
    """

    _parsers: Dict[ParserType, Type] = {
        ParserType.MARKDOWN: MarkdownParser,
    }

    def __init__(self) -> None:
        """Initialize the parser factory."""
        logger.info(
            "parser_factory_initialized",
            available_parsers=list(self._parsers.keys()),
        )

    async def create(self, parser_type: ParserType, **kwargs):
        """
        Create a new parser instance.

        Args:
            parser_type: Type of parser to create
            **kwargs: Additional arguments for parser initialization

        Returns:
            Parser instance

        Raises:
            ValueError: If parser type is not supported
        """
        if parser_type not in self._parsers:
            raise ValueError(f"Unsupported parser type: {parser_type}")

        parser_class = self._parsers[parser_type]
        parser = parser_class(**kwargs)

        logger.debug("parser_created", type=parser_type)
        return parser

    @classmethod
    def register_parser(cls, parser_type: ParserType, parser_class: Type) -> None:
        """
        Register a new parser type.

        Args:
            parser_type: Parser type identifier
            parser_class: Parser class to register
        """
        cls._parsers[parser_type] = parser_class
        logger.info("parser_registered", type=parser_type)

    def get_available_parsers(self) -> list[str]:
        """Get list of available parser types."""
        return [pt.value for pt in self._parsers.keys()]