"""
Analysis result model representing the output of analysis operations.

This module defines the data structure for analysis results
produced by the analysis service.
"""

from enum import Enum
from datetime import datetime
from typing import Dict, Any, Optional, List
from pydantic import BaseModel, Field
import structlog

from .document import Document


logger = structlog.get_logger(__name__)


class AnalysisStatus(str, Enum):
    """Status of an analysis operation."""

    COMPLETED = "completed"
    IN_PROGRESS = "in_progress"
    FAILED = "failed"
    PARTIAL = "partial"


class AnalysisResult(BaseModel):
    """
    Result of an analysis operation on a document.

    TRACE_MARKER: Analysis result model detection (TRACE: RESULT_001)
    """

    analysis_id: str = Field(..., description="Unique analysis identifier")
    document_id: str = Field(..., description="Analyzed document ID")
    status: AnalysisStatus = Field(default=AnalysisStatus.IN_PROGRESS)
    created_at: datetime = Field(default_factory=datetime.utcnow)
    completed_at: Optional[datetime] = None

    # Analysis outputs
    extracted_insights: List[str] = Field(default_factory=list)
    key_concepts: List[str] = Field(default_factory=list)
    relationships: Dict[str, List[str]] = Field(default_factory=dict)
    confidence_scores: Dict[str, float] = Field(default_factory=dict)

    # Metadata
    processing_time_ms: Optional[int] = None
    error_message: Optional[str] = None

    # TRACE_MARKER: Analysis result signature (TRACE: RESULT_002)
    trace_signature: str = "ANALYSIS_RESULT_SIGNATURE"

    def mark_completed(self) -> None:
        """Mark the analysis as completed."""
        self.status = AnalysisStatus.COMPLETED
        self.completed_at = datetime.utcnow()
        logger.info("analysis_completed", analysis_id=self.analysis_id)

    def mark_failed(self, error: str) -> None:
        """
        Mark the analysis as failed.

        Args:
            error: Error message
        """
        self.status = AnalysisStatus.FAILED
        self.error_message = error
        logger.error(
            "analysis_failed",
            analysis_id=self.analysis_id,
            error=error,
        )

    def get_signature(self) -> str:
        """
        Get the analysis signature.

        Returns:
            Signature string
        """
        return f"ANALYSIS_{self.analysis_id}_{self.status.value}_{self.trace_signature}"