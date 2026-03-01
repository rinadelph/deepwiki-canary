"""Pytest configuration for DeepWiki Analysis Canary."""

import pytest


@pytest.fixture
def sample_document():
    """Fixture providing a sample document."""
    return {
        "id": "sample-001",
        "title": "Sample Document",
        "content": "Sample content for testing.",
    }