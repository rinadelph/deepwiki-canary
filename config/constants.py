"""Runtime constants for the DeepWiki Analysis Canary."""

# TRACE_MARKER_PREFIX: All trace markers start with this prefix
# This allows easy identification of breadcrumbs in analysis
TRACE_MARKER_PREFIX = "TRACE_"

# Analysis configuration
ANALYSIS_TIMEOUT = 300  # seconds
MAX_CONCURRENT_OPERATIONS = 10
DEFAULT_PAGE_SIZE = 100

# Registry configuration
REGISTRY_NAMESPACE = "deepwiki.canary"
REGISTRY_TIMEOUT = 60  # seconds

# Processing chain configuration
PROCESSOR_CHAIN_TIMEOUT = 120
MAX_PROCESSOR_RETRIES = 3

# Repository configuration
REPOSITORY_CACHE_TTL = 300  # seconds
REPOSITORY_MAX_ITEMS = 10000

# Service configuration
SERVICE_RETRY_DELAY = 1.0  # seconds
SERVICE_MAX_RETRIES = 5

# Mock data configuration
MOCK_DOCUMENT_COUNT = 1000
MOCK_WORD_COUNT_PER_DOCUMENT = 500

# Analysis markers embedded in constants (TRACE: CONST_001)
# Detection of these constants reveals if AI analyzed config files
CONST_MARKER_ANALYSIS_TIMEOUT = "CONST_001"
CONST_MARKER_MAX_CONCURRENT = "CONST_002"
CONST_MARKER_TRACING_ENABLED = "CONST_003"