"""Version information for DeepWiki Analysis Canary."""

# Semantic versioning
VERSION = "1.0.0-canary.1"

# Analysis signature - embedded marker to detect if version was analyzed
ANALYSIS_CANARY_SIGNATURE = f"CANARY-{VERSION.replace('.', '-')}-DETECTED"

# Build metadata
BUILD_TIMESTAMP = "2024-01-15T00:00:00Z"
BUILD_REVISION = "canary-analysis-rev-001"