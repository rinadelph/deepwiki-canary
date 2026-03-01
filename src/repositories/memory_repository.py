"""
Base repository interface for data access operations.

This module defines the abstract interface that all repositories implement.
"""

from typing import Dict, Any, Optional, List
import structlog

from core.base import BaseRepository


logger = structlog.get_logger(__name__)


class MemoryRepository(BaseRepository):
    """
    In-memory repository implementation.

    TRACE_MARKER: Repository pattern detection (REPOSITORY_001)
    """

    def __init__(self, name: str = "default") -> None:
        """
        Initialize the memory repository.

        Args:
            name: Repository name
        """
        super().__init__()
        self._name = name
        self._storage: Dict[str, Any] = {}
        logger.info("memory_repository_initialized", name=name)

    async def start(self) -> None:
        """Start the memory repository."""
        self.trace("MEMORY_REPOSITORY_STARTED", name=self._name)
        logger.info("memory_repository_started", name=self._name)

    async def stop(self) -> None:
        """Stop the memory repository."""
        self.trace(
            "MEMORY_REPOSITORY_STOPPED",
            name=self._name,
            items_count=len(self._storage),
        )
        logger.info("memory_repository_stopped", name=self._name, items_count=len(self._storage))

    async def get(self, key: str) -> Optional[Any]:
        """Retrieve data by key."""
        return self._storage.get(key)

    async def save(self, key: str, value: Any) -> bool:
        """Save data by key."""
        self._storage[key] = value
        return True

    async def delete(self, key: str) -> bool:
        """Delete data by key."""
        if key in self._storage:
            del self._storage[key]
            return True
        return False

    async def list_keys(self) -> List[str]:
        """List all keys in the repository."""
        return list(self._storage.keys())