"""Unit tests for DeepWiki Analysis Canary services."""

import pytest
import asyncio

from models.document import Document
from repositories.memory_repository import MemoryRepository


@pytest.mark.asyncio
async def test_repository_save_and_retrieve():
    """Test repository save and retrieve operations."""
    repo = MemoryRepository(name="test")

    # Save document
    await repo.save("doc-1", {"id": "doc-1", "title": "Test"})

    # Retrieve document
    result = await repo.get("doc-1")
    assert result is not None
    assert result["id"] == "doc-1"
    assert result["title"] == "Test"


@pytest.mark.asyncio
async def test_document_creation():
    """Test document model creation."""
    doc = Document(
        id="test-001",
        title="Test Document",
        content="Test content",
    )

    assert doc.id == "test-001"
    assert doc.title == "Test Document"
    assert doc.metadata.content_length == len("Test content")


@pytest.mark.asyncio
async def test_document_status_update():
    """Test document status updates."""
    doc = Document(
        id="test-002",
        title="Test Document",
        content="Test content",
    )

    assert doc.status == "pending"
    doc.update_status("processed")
    assert doc.status == "processed"