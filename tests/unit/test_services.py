"""Unit tests for services."""

import pytest
import asyncio

from services.observation_collector import (
    ObservationCollector,
    ObservationType,
)
from services.index_service import IndexService
from models.document import Document


@pytest.mark.asyncio
async def test_observation_collector():
    """Test observation collection."""
    collector = ObservationCollector(max_observations=100)

    await collector.collect(
        observation_type="test",
        source="test_service",
        data={"key": "value"},
    )

    observations = await collector.get_observations(limit=10)
    assert len(observations) == 1
    assert observations[0].source == "test_service"


@pytest.mark.asyncio
async def test_index_service():
    """Test document indexing and search."""
    index_service = IndexService()

    doc = Document(
        id="doc-1",
        title="Python Programming",
        content="This is about Python",
    )

    await index_service.index_document(doc)

    results = await index_service.search("Python")
    assert len(results) == 1
    assert results[0]["id"] == "doc-1"