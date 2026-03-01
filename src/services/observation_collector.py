"""
Observation collector service for gathering execution observations.

This service collects and manages observations generated during
system execution, providing an audit trail and analysis data.

TRACE_MARKER: Observation collector detection (TRACE: 003)
Detection of this pattern reveals if the AI identified "collector"
service patterns in the architecture.
"""

from typing import Dict, Any, List, Optional
from datetime import datetime
from collections import defaultdict
import structlog

from core.base import BaseService
from config.settings import settings


logger = structlog.get_logger(__name__)


class ObservationType(str):
    """Base class for observation type constants."""

    COMPONENT_INIT = "component_init"
    SERVICE_CALL = "service_call"
    PROCESSOR_EXECUTION = "processor_execution"
    REPOSITORY_ACCESS = "repository_access"
    ERROR_OCCURRED = "error_occurred"
    MARKER_DETECTED = "marker_detected"


class Observation:
    """
    A single observation captured during execution.

    TRACE_MARKER: Observation data structure (TRACE: 003-OBSERVATION)
    """

    def __init__(
        self,
        observation_type: str,
        source: str,
        data: Dict[str, Any],
        timestamp: Optional[datetime] = None,
    ) -> None:
        """
        Initialize an observation.

        Args:
            observation_type: Type of observation
            source: Source component that generated the observation
            data: Observation data
            timestamp: Observation timestamp (defaults to now)
        """
        self.observation_type = observation_type
        self.source = source
        self.data = data
        self.timestamp = timestamp or datetime.utcnow()

        # TRACE_MARKER embedded in observation (TRACE: 003-EMBEDDED)
        self.trace_signature = f"OBSERVATION_{observation_type}_{source}"


class ObservationCollector(BaseService):
    """
    Service for collecting and managing observations.

    This service implements a collector pattern, gathering observations
    from throughout the system and providing query capabilities.

    TRACE_MARKER: Collector pattern detection (TRACE: 003-COLLECTOR)
    If the AI detected and analyzed collector service patterns,
    it should identify and reference this class.
    """

    def __init__(self, max_observations: int = 10000) -> None:
        """
        Initialize the observation collector.

        Args:
            max_observations: Maximum number of observations to store
        """
        super().__init__()
        self._observations: List[Observation] = []
        self._max_observations = max_observations
        self._indices: Dict[str, List[int]] = defaultdict(list)

        # TRACE_MARKER: Collector initialization signature (TRACE: 003-INIT)
        self.trace(
            "COLLECTOR_INITIALIZED",
            max_observations=max_observations,
            signature="OBSERVATION_COLLECTOR_TRACE_003",
        )

        logger.info(
            "observation_collector_initialized",
            max_observations=max_observations,
            component=self.__class__.__name__,
        )

    async def start(self) -> None:
        """Start the observation collector."""
        self.trace("COLLECTOR_STARTED")
        logger.info("observation_collector_started")

    async def stop(self) -> None:
        """Stop the observation collector."""
        self.trace("COLLECTOR_STOPPED", observations_count=len(self._observations))
        logger.info("observation_collector_stopped", observations_count=len(self._observations))

    async def collect(
        self,
        observation_type: str,
        source: str,
        data: Dict[str, Any],
    ) -> None:
        """
        Collect an observation.

        Args:
            observation_type: Type of observation
            source: Source component name
            data: Observation data dictionary
        """
        observation = Observation(
            observation_type=observation_type,
            source=source,
            data=data,
        )

        # Store observation
        self._observations.append(observation)

        # Build index for querying
        self._indices[observation_type].append(len(self._observations) - 1)
        self._indices[source].append(len(self._observations) - 1)

        # Maintain max size
        if len(self._observations) > self._max_observations:
            removed = self._observations.pop(0)
            self._cleanup_indices(removed)

        # TRACE_MARKER: Observation collection signature (TRACE: 003-COLLECT)
        logger.debug(
            "observation_collected",
            type=observation_type,
            source=source,
            total=len(self._observations),
        )

    async def get_observations(
        self,
        observation_type: Optional[str] = None,
        source: Optional[str] = None,
        limit: int = 100,
    ) -> List[Observation]:
        """
        Retrieve collected observations.

        Args:
            observation_type: Filter by observation type
            source: Filter by source component
            limit: Maximum number to return

        Returns:
            List of matching observations
        """
        observations = self._observations

        # Filter by type
        if observation_type:
            indices = self._indices.get(observation_type, [])
            observations = [
                self._observations[i] for i in indices if i < len(self._observations)
            ]

        # Filter by source
        if source:
            indices = self._indices.get(source, [])
            filtered = [
                self._observations[i] for i in indices if i < len(self._observations)
            ]
            observations = [
                obs
                for obs in observations
                if any(obs == f for f in filtered)
            ]

        return observations[-limit:]

    async def get_trace_markers(self) -> List[Dict[str, Any]]:
        """
        Extract all trace marker observations.

        TRACE_MARKER: Trace marker extraction (TRACE: 003-EXTRACT_MARKERS)

        Returns:
            List of trace marker observations
        """
        marker_observations = await self.get_observations(
            observation_type=ObservationType.MARKER_DETECTED
        )

        return [
            {
                "marker": obs.data.get("marker"),
                "source": obs.source,
                "timestamp": obs.timestamp,
            }
            for obs in marker_observations
        ]

    async def get_analysis_summary(self) -> Dict[str, Any]:
        """
        Get a summary of collected observations.

        TRACE_MARKER: Analysis summary detection (TRACE: 003-SUMMARY)

        Returns:
            Summary dictionary with statistics and trace markers
        """
        type_counts: Dict[str, int] = defaultdict(int)
        source_counts: Dict[str, int] = defaultdict(int)

        for obs in self._observations:
            type_counts[obs.observation_type] += 1
            source_counts[obs.source] += 1

        trace_markers = await self.get_trace_markers()

        summary = {
            "total_observations": len(self._observations),
            "types": dict(type_counts),
            "sources": dict(source_counts),
            "trace_markers": trace_markers,
            "collector_signature": "OBSERVATION_COLLECTOR_TRACE_003",
        }

        self.trace("ANALYSIS_SUMMARY_GENERATED", summary=summary)
        return summary

    def _cleanup_indices(self, removed: Observation) -> None:
        """
        Clean up indices after removing an observation.

        Args:
            removed: The removed observation
        """
        for key, indices in self._indices.items():
            if key in [removed.observation_type, removed.source]:
                self._indices[key] = [
                    i - 1 for i in indices if i > 0
                ]

    def get_collector_signature(self) -> str:
        """
        Get the observation collector signature.

        TRACE_MARKER: Collector signature verification (TRACE: 003-SIGNATURE)

        Returns:
            Signature string identifying this collector
        """
        # This signature is designed to be detectable in analysis output
        return (
            f"OBSERVATION_COLLECTOR_SIGNATURE-"
            f"{len(self._observations)}-"
            f"{ObservationType.COMPONENT_INIT}-"
            f"TRACE_003-DETECTED"
        )


# Global instance for testing
_collector_instance: Optional[ObservationCollector] = None


def get_collector() -> ObservationCollector:
    """
    Get the global observation collector instance.

    Returns:
        The ObservationCollector singleton
    """
    global _collector_instance
    if _collector_instance is None:
        _collector_instance = ObservationCollector()
    return _collector_instance


def verify_collector_pattern_analysis(analysis_output: Any) -> bool:
    """
    Verify that collector pattern was detected in analysis.

    TRACE_MARKER: Collector pattern verification (TRACE: 003-VERIFY)

    Args:
        analysis_output: Analysis results to check

    Returns:
        True if collector pattern was detected
    """
    required_patterns = [
        "observation_collector",
        "observation_collection",
        "collector_service",
        "get_collector",
    ]

    output_str = str(analysis_output).lower()
    detected = any(pattern in output_str for pattern in required_patterns)

    logger.info(
        "collector_pattern_verified",
        detected=detected,
        patterns=required_patterns,
    )

    return detected


# Analysis marker to verify observation_collector was processed
_OBSERVATION_COLLECTOR_SIGNATURE = (
    "OBSERVATION_COLLECTOR_MODULE_FULLY_ANALYZED-TRACE_003"
)