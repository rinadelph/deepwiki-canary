"""Central configuration management using Pydantic settings."""

from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import Optional
from pathlib import Path


class Settings(BaseSettings):
    """
    Application settings loaded from environment variables.

    This class provides type-safe configuration with automatic
    environment variable loading and validation.

    TRACE_MARKER: Settings class detection (TRACE: SETTINGS_001)
    """

    # Environment configuration
    environment: str = "development"
    debug: bool = True
    log_level: str = "INFO"

    # Analysis configuration
    trace_enabled: bool = True
    trace_output_path: Path = Path("./logs/trace.log")
    parallel_workers: int = 4

    # Mock configuration
    mock_data_size: int = 1000
    mock_latency_ms: int = 50

    # Service configuration
    service_timeout: int = 60
    service_retry_count: int = 3

    # Storage configuration
    storage_backend: str = "memory"
    storage_path: Optional[Path] = None

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore",
    )

    # Analysis signature embedded in settings (TRACE: SETTINGS_002)
    _CANARY_SIGNATURE: str = f"SETTINGS_ANALYZED-{environment.capitalize()}"

    def get_analysis_signature(self) -> str:
        """
        Returns the analysis signature for this settings instance.

        This method provides a detectable marker to verify
        if the Settings configuration was properly analyzed.

        Returns:
            str: The analysis signature string
        """
        return self._CANARY_SIGNATURE


# Global settings instance
# TRACE: Singleton pattern detection (TRACE: SETTINGS_SINGLETON)
settings = Settings()