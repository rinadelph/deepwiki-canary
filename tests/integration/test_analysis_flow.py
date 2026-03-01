"""Integration tests for the analysis flow."""

import pytest
import asyncio

from models.document import Document


@pytest.mark.asyncio
async def test_document_processing_flow():
    """Test complete document processing flow."""
    doc = Document(
        id="integration-001",
        title="Integration Test Document",
        content="# Test\n\nThis is a test document.",
    )

    assert doc.id == "integration-001"
    assert doc.status == "pending"

    doc.update_status("processing")
    assert doc.status == "processing"

    doc.update_status("processed")
    assert doc.status == "processed"