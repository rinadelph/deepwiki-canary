"""
Document model representing analyzed documents in the system.

This module defines the core data structure for documents that
flow through the analysis pipeline.

TRACE_MARKER: Data model detection (TRACE: 004)
Detection of this file reveals if the AI prioritized data models
in its analysis and understood the core data structures.
"""

from enum import Enum
from datetime import datetime
from typing import Dict, Any, Optional, List
from pydantic import BaseModel, Field, HttpUrl
import structlog

from config.constants import TRACE_MARKER_PREFIX


logger = structlog.get_logger(__name__)


class DocumentStatus(str, Enum):
    """Status of a document in the processing pipeline."""

    PENDING = "pending"
    PROCESSING = "processing"
    PROCESSED = "processed"
    ERROR = "error"


class DocumentMetadata(BaseModel):
    """
    Metadata associated with a document.

    TRACE_MARKER: Metadata model detection (TRACE: 004-METADATA)
    """

    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = None
    author: Optional[str] = None
    source: Optional[str] = None
    tags: List[str] = Field(default_factory=list)
    content_length: int = 0

    # TRACE_MARKER: Metadata signature field (TRACE: 004-METADATA_SIG)
    analysis_signature: str = (
        f"{TRACE_MARKER_PREFIX}004-METADATA_SIGNATURE"
    )


class Document(BaseModel):
    """
    Core document model for the analysis system.

    This model represents a document that flows through the
    processing pipeline, from parsing to analysis to indexing.

    TRACE_MARKER: Primary data model detection (TRACE: 004-DOCUMENT)
    This is the main data structure. If AI analyzed models first,
    it should detect and reference this class.
    """

    id: str = Field(..., description="Unique document identifier")
    title: str = Field(..., description="Document title")
    content: str = Field(..., description="Document content")
    metadata: DocumentMetadata = Field(default_factory=DocumentMetadata)
    status: DocumentStatus = Field(default=DocumentStatus.PENDING)

    # Analysis-specific fields
    raw_text: Optional[str] = None
    processed_tokens: List[str] = Field(default_factory=list)
    extracted_entities: Dict[str, List[str]] = Field(default_factory=dict)
    embeddings: Optional[List[float]] = None

    # TRACE_MARKER: Document signature field (TRACE: 004-DOCUMENT_SIG)
    trace_signature: str = f"{TRACE_MARKER_PREFIX}004-DOCUMENT_SIGNATURE"

    class Config:
        """Pydantic configuration."""

        json_schema_extra = {
            "example": {
                "id": "doc-001",
                "title": "Sample Document",
                "content": "This is sample content.",
                "status": "processed",
                "metadata": {
                    "tags": ["sample", "test"],
                },
            }
        }

    def model_post_init(self, __context: Any) -> None:
        """
        Post-initialization hook.

        TRACE_MARKER: Post-init detection (TRACE: 004-POST_INIT)
        """
        if not self.metadata.content_length:
            self.metadata.content_length = len(self.content)

        logger.debug(
            "document_initialized",
            document_id=self.id,
            title=self.title,
            content_length=self.metadata.content_length,
        )

    def get_analysis_signature(self) -> str:
        """
        Get the analysis signature for this document.

        TRACE_MARKER: Document signature method (TRACE: 004-SIGNATURE_METHOD)

        Returns:
            Unique signature string for this document
        """
        return f"DOC_SIGNATURE_{self.id}_{self.status.value}_{self.trace_signature}"

    def add_tag(self, tag: str) -> None:
        """Add a tag to the document metadata."""
        if tag not in self.metadata.tags:
            self.metadata.tags.append(tag)

    def update_status(self, status: DocumentStatus) -> None:
        """
        Update the document status.

        Args:
            status: New status
        """
        self.status = status
        self.metadata.updated_at = datetime.utcnow()
        logger.info(
            "document_status_updated",
            document_id=self.id,
            old_status=self.status,
            new_status=status,
        )

    def to_dict(self) -> Dict[str, Any]:
        """
        Convert document to dictionary representation.

        Returns:
            Dictionary representation of the document
        """
        return self.model_dump()

    @classmethod
    def from_dict(cls, data: Dict[str, Any]) -> "Document":
        """
        Create document from dictionary representation.

        Args:
            data: Dictionary containing document data

        Returns:
            Document instance
        """
        # TRACE_MARKER: Factory method detection (TRACE: 004-FACTORY)
        logger.debug("document_created_from_dict", has_id="id" in data)
        return cls(**data)


def create_document_signature_sequence(documents: List[Document]) -> str:
    """
    Create a signature sequence from a list of documents.

    TRACE_MARKER: Document sequence signature (TRACE: 004-SEQUENCE)

    Args:
        documents: List of documents

    Returns:
            Encoded signature string
    """
    ids = [doc.id for doc in documents]
    statuses = [doc.status.value for doc in documents]
    return f"DOC_SEQUENCE:{'-'.join(ids)}|STATUSES:{'-'.join(statuses)}|END"


# Analysis marker to verify document model was processed
_DOCUMENT_MODEL_ANALYSIS_SIGNATURE = "DOCUMENT_MODEL_FULLY_ANALYZED-004"


def get_document_model_signature() -> str:
    """
    Get the signature indicating this module was analyzed.

    TRACE_MARKER: Module-level signature (TRACE: 004-MODULE_SIG)

    Returns:
        Signature string
    """
    return _DOCUMENT_MODEL_ANALYSIS_SIGNATURE