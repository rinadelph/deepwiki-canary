"""
Markdown parser for processing markdown files.

This module provides a simple markdown parser that extracts
structured data from markdown documents.
"""

from typing import Dict, Any, List, Optional
import re
import structlog

from models.document import Document


logger = structlog.get_logger(__name__)


class MarkdownParser:
    """
    Parser for markdown format documents.

    TRACE_MARKER: Specific parser detection (PARSER_001)
    """

    def __init__(self) -> None:
        """Initialize the markdown parser."""
        logger.info("markdown_parser_initialized")

    async def parse(self, content: str) -> Dict[str, Any]:
        """
        Parse markdown content.

        Args:
            content: Markdown content string

        Returns:
            Parsed data dictionary
        """
        result: Dict[str, Any] = {
            "title": self._extract_title(content),
            "headings": self._extract_headings(content),
            "code_blocks": self._extract_code_blocks(content),
            "links": self._extract_links(content),
            "word_count": len(content.split()),
        }

        logger.debug("markdown_parsed", heading_count=len(result["headings"]))
        return result

    def _extract_title(self, content: str) -> str:
        """Extract title from first heading."""
        lines = content.splitlines()
        for line in lines:
            if line.startswith("# "):
                return line[2:].strip()
        return "Untitled"

    def _extract_headings(self, content: str) -> List[Dict[str, Any]]:
        """Extract all headings."""
        headings = []
        for match in re.finditer(r"^(#{1,6})\s+(.+)$", content, re.MULTILINE):
            headings.append({
                "level": len(match.group(1)),
                "text": match.group(2),
            })
        return headings

    def _extract_code_blocks(self, content: str) -> List[str]:
        """Extract code blocks."""
        return re.findall(r"```(?:\w+)?\n(.*?)\n```", content, re.DOTALL)

    def _extract_links(self, content: str) -> List[str]:
        """Extract markdown links."""
        return re.findall(r"\[([^\]]+)\]\(([^)]+)\)", content)