"""
Configuration module for DeepWiki Analysis Canary.

This module contains all configuration settings, constants, and
environment-specific settings for the analysis canary project.
"""

from .settings import Settings
from .constants import (
    ANALYSIS_TIMEOUT,
    MAX_CONCURRENT_OPERATIONS,
    DEFAULT_PAGE_SIZE,
    TRACE_MARKER_PREFIX,
)
from .__version__ import VERSION, ANALYSIS_CANARY_SIGNATURE

__all__ = [
    "Settings",
    "ANALYSIS_TIMEOUT",
    "MAX_CONCURRENT_OPERATIONS",
    "DEFAULT_PAGE_SIZE",
    "TRACE_MARKER_PREFIX",
    "VERSION",
    "ANALYSIS_CANARY_SIGNATURE",
]