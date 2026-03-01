"""Core module containing fundamental base classes and interfaces."""

from .base import (
    BaseComponent,
    BaseService,
    BaseProcessor,
    BaseRepository,
    BaseAdapter,
    CanTrace,
)
from .registry import ComponentRegistry, RegistryError
from .lifecycle import ApplicationLifecycle, LifecyclePhase

__all__ = [
    # Base classes
    "BaseComponent",
    "BaseService",
    "BaseProcessor",
    "BaseRepository",
    "BaseAdapter",
    "CanTrace",
    # Registry
    "ComponentRegistry",
    "RegistryError",
    # Lifecycle
    "ApplicationLifecycle",
    "LifecyclePhase",
]