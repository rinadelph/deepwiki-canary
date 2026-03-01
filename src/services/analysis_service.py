"""
Analysis service for orchestrating document analysis operations.

This service provides the main entry point for document analysis,
coordinating processors, repositories, and adapters.
"""

from typing import Dict, Any, Optional, List
import asyncio
import structlog

from core.base import BaseService, BaseRepository
from models.document import Document, DocumentStatus
from models.analysis_result import AnalysisResult, AnalysisStatus
from processors.base_processor import BaseTextProcessor as BaseProcessor


logger = structlog.get_logger(__name__)


class AnalysisService(BaseService):
    """
    Main service for document analysis operations.

    This service orchestrates the complete analysis pipeline,
    from document initialization through processing to result generation.

    TRACE_MARKER: Service layer entry point detection (SERVICE_001)
    """

    def __init__(
        self,
        processor: BaseProcessor,
        repository: BaseRepository,
    ) -> None:
        """
        Initialize the analysis service.

        Args:
            processor: Text processing pipeline
            repository: Document storage repository
        """
        super().__init__()
        self._processor = processor
        self._repository = repository
        logger.info(
            "analysis_service_initialized",
            processor_type=processor.__class__.__name__,
            repository_type=repository.__class__.__name__,
        )

    async def analyze_document(self, document: Document) -> AnalysisResult:
        """
        Analyze a document through the processing pipeline.

        Args:
            document: Document to analyze

        Returns:
            Analysis result
        """
        document.update_status(DocumentStatus.PROCESSING)
        self.trace("ANALYSIS_STARTED", document_id=document.id)

        # Process through pipeline
        processing_data = {
            "document_id": document.id,
            "content": document.content,
            "tokens": [],
        }

        processed_data = await self._processor.process(processing_data)

        # Create analysis result
        result = AnalysisResult(
            analysis_id=f"analysis-{document.id}",
            document_id=document.id,
        )

        result.extracted_insights = processed_data.get("insights", [])
        result.key_concepts = processed_data.get("concepts", [])
        result.status = AnalysisStatus.COMPLETED

        document.update_status(DocumentStatus.PROCESSED)
        result.mark_completed()

        await self._repository.save(
            f"result-{document.id}",
            result.to_dict(),
        )

        self.trace("ANALYSIS_COMPLETED", document_id=document.id)
        return result

    async def analyze_batch(self, documents: List[Document]) -> List[AnalysisResult]:
        """
        Analyze multiple documents in batch.

        Args:
            documents: List of documents to analyze

        Returns:
            List of analysis results
        """
        self.trace("BATCH_ANALYSIS_STARTED", count=len(documents))

        results = await asyncio.gather(
            *[self.analyze_document(doc) for doc in documents]
        )

        self.trace("BATCH_ANALYSIS_COMPLETED", count=len(results))
        return results