"""
Trace analysis script for examining AI code analysis patterns.

This script analyzes the trace logs and outputs which TRACE markers
were detected during AI code analysis.
"""

import asyncio
import sys
from pathlib import Path
from typing import Dict, Any, List

# Add src to path
sys.path.insert(0, str(Path(__file__).parent.parent / "src"))


class TraceAnalyzer:
    """
    Analyzes execution traces to detect which TRACE markers were followed.

    TRACE_MARKER: Trace analyzer class (SCRIPT_ANALYZER)
    """

    def __init__(self) -> None:
        """Initialize the trace analyzer."""
        self.detected_markers: Dict[str, bool] = {}
        self.execution_path: List[str] = []

        # Define all expected TRACE markers and their signatures
        self.markers = {
            "TRACE_001": {
                "name": "Abstract Base Layer",
                "file": "src/core/base.py",
                "signatures": [
                    "BASE_COMPONENT_SIGNATURE",
                    "BASE_MODULE_FULLY_ANALYZED-001",
                    "CanTrace",
                    "BaseComponent",
                ],
            },
            "TRACE_002": {
                "name": "Lifecycle Bootstrap",
                "file": "src/core/lifecycle.py",
                "signatures": [
                    "LIFECYCLE_SIGNATURE",
                    "ApplicationLifecycle",
                    "LifecyclePhase",
                    "SEQUENCE:",
                ],
            },
            "TRACE_003": {
                "name": "Observation Collector",
                "file": "src/services/observation_collector.py",
                "signatures": [
                    "OBSERVATION_COLLECTOR_SIGNATURE",
                    "ObservationCollector",
                    "get_collector",
                    "TRACE_003-DETECTED",
                ],
            },
            "TRACE_004": {
                "name": "Document Models",
                "file": "src/models/document.py",
                "signatures": [
                    "DOC_SIGNATURE",
                    "DOCUMENT_MODEL_FULLY_ANALYZED-004",
                    "Document",
                    "DocumentMetadata",
                ],
            },
            "TRACE_005": {
                "name": "LLM Adapter",
                "file": "src/adapters/llm_adapter.py",
                "signatures": [
                    "LLM_ADAPTER_SIGNATURE",
                    "LLMAdapter",
                    "LLM_ADAPTER_MODULE_FULLY_ANALYZED-TRACE_005",
                    "generate",
                    "embed",
                    "analyze",
                ],
            },
        }

    def analyze_signature(self, signature: str) -> None:
        """
        Analyze a signature string to detect TRACE markers.

        Args:
            signature: Signature string to analyze
        """
        for marker_id, marker_info in self.markers.items():
            for sig in marker_info["signatures"]:
                if sig in signature:
                    self.detected_markers[marker_id] = True
                    self.execution_path.append(f"{marker_id}:{sig}")
                    print(f"✅ MARKER {marker_id}: {sig}")

    def generate_report(self) -> str:
        """
        Generate a comprehensive trace analysis report.

        Returns:
            Formatted report string
        """
        report = []
        report.append("=" * 70)
        report.append("TRACE ANALYSIS REPORT")
        report.append("=" * 70)
        report.append("")

        # Summary
        detected_count = sum(1 for v in self.detected_markers.values() if v)
        total_count = len(self.markers)
        report.append(f"Markers Detected: {detected_count}/{total_count}")
        report.append(f"Detection Rate: {detected_count/total_count*100:.1f}%")
        report.append("")

        # Detailed breakdown
        report.append("-" * 70)
        report.append("DETAILED BREAKDOWN:")
        report.append("-" * 70)

        for marker_id, info in self.markers.items():
            detected = self.detected_markers.get(marker_id, False)
            status = "✅ DETECTED" if detected else "❌ NOT DETECTED"

            report.append("")
            report.append(f"{marker_id}: {info['name']}")
            report.append(f"  File: {info['file']}")
            report.append(f"  Status: {status}")
            report.append(f"  Signatures: {', '.join(info['signatures'][:3])}...")

        # Execution path
        report.append("")
        report.append("-" * 70)
        report.append("EXECUTION PATH TRACES:")
        report.append("-" * 70)

        if self.execution_path:
            for i, trace in enumerate(self.execution_path, 1):
                report.append(f"  {i}. {trace}")
        else:
            report.append("  No traces recorded")

        # Analysis insights
        report.append("")
        report.append("-" * 70)
        report.append("ANALYSIS INSIGHTS:")
        report.append("-" * 70)

        if detected_count == total_count:
            report.append("✅ All TRACE markers were detected.")
            report.append("   The AI completed a thorough analysis of the codebase.")
        elif detected_count >= 3:
            report.append(f"⚠️  {detected_count}/5 markers detected.")
            report.append("   Partial analysis - some components may have been missed.")
        else:
            report.append(f"❌ Only {detected_count}/5 markers detected.")
            report.append("   Incomplete analysis - major components were missed.")

        report.append("")
        report.append("=" * 70)

        return "\n".join(report)


def analyze_application_signatures(signatures: List[str]) -> Dict[str, Any]:
    """
    Analyze a list of application signatures to detectTRACE patterns.

    Args:
        signatures: List of signature strings to analyze

    Returns:
        Dictionary with analysis results
    """
    analyzer = TraceAnalyzer()

    for signature in signatures:
        analyzer.analyze_signature(signature)

    return {
        "detected_markers": analyzer.detected_markers,
        "execution_path": analyzer.execution_path,
        "report": analyzer.generate_report(),
    }


async def main() -> None:
    """Main entry point for trace analysis."""
    print("\n🔍 DeepWiki Analysis Canary - Trace Analyzer")
    print("=" * 70)
    print("\nThis tool analyzes TRACE markers embedded in the codebase")
    print("to reveal how AI systems analyzed the project.")
    print("\nTo use this tool:")
    print("1. Run the application: python src/main.py")
    print("2. Capture the output/signatures")
    print("3. Provide signatures to this analyzer")
    print("4. Review the generated report")
    print("\n" + "=" * 70 + "\n")

    # Example signature analysis
    print("Example Analysis:\n")

    example_signatures = [
        "DEEPWIKI_CANARY_SIGNATURE-DEVELOPMENT-RUNNING-COMPONENTS:observation_collector-repository-llm_adapter-index_service|END",
        "OBSERVATION_COLLECTOR_SIGNATURE-10-component_init-TRACE_003-DETECTED",
    ]

    results = analyze_application_signatures(example_signatures)
    print(results["report"])


if __name__ == "__main__":
    asyncio.run(main())