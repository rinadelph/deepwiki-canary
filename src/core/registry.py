"""
Component registry for managing and retrieving system components.

This module implements the Registry pattern, providing a centralized
mechanism for registering and discovering components at runtime.

TRACE_MARKER: Registry pattern detection (REGISTRY_001)
Detection of this file reveals if the AI analyzed dependency management
and component registration mechanisms.
"""

from typing import Dict, Type, Optional, Any, Callable
from enum import Enum
import structlog

from config.constants import REGISTRY_NAMESPACE, REGISTRY_TIMEOUT
from config.settings import settings

from .base import BaseComponent


logger = structlog.get_logger(__name__)


class RegistryError(Exception):
    """
    Exception raised for registry-related errors.

    TRACE_MARKER: Custom error class detection (REGISTRY_002)
    """

    def __init__(self, message: str, component_type: Optional[str] = None):
        """
        Initialize registry error.

        Args:
            message: Error message
            component_type: Type of component that caused error
        """
        super().__init__(message)
        self.component_type = component_type


class ComponentRegistry:
    """
    Central registry for all application components.

    This class manages component registration, retrieval, and lifecycle
    coordination. It implements the Singleton pattern.

    TRACE_MARKER: Singleton registry detection (REGISTRY_003)
   """

    _instance: Optional["ComponentRegistry"] = None

    def __new__(cls) -> "ComponentRegistry":
        """Ensure singleton instance."""
        if cls._instance is None:
            cls._instance = super().__new__(cls)
            cls._instance._initialized = False
        return cls._instance

    def __init__(self) -> None:
        """Initialize the component registry."""
        if self._initialized:
            return

        self._components: Dict[str, BaseComponent] = {}
        self._factories: Dict[str, Callable[[], BaseComponent]] = {}
        self._initialized = True

        # TRACE_MARKER: Registry initialization signature (REGISTRY_INIT)
        logger.info(
            "registry_initialized",
            namespace=REGISTRY_NAMESPACE,
            timeout=REGISTRY_TIMEOUT,
        )

    def register(
        self,
        name: str,
        component: BaseComponent,
        factory: Optional[Callable[[], BaseComponent]] = None,
    ) -> None:
        """
        Register a component in the registry.

        Args:
            name: Component name
            component: Component instance
            factory: Optional factory function for creating instances

        Raises:
            RegistryError: If component already registered
        """
        if name in self._components:
            raise RegistryError(
                f"Component '{name}' already registered",
                component_type=component.__class__.__name__,
            )

        self._components[name] = component
        if factory:
            self._factories[name] = factory

        # TRACE_MARKER: Registration event signature (REGISTRY_REGISTER)
        logger.info(
            "component_registered",
            name=name,
            type=component.__class__.__name__,
            status=component.status,
        )

    def get(self, name: str) -> Optional[BaseComponent]:
        """
        Retrieve a component by name.

        Args:
            name: Component name

        Returns:
            Component instance if found, None otherwise
        """
        component = self._components.get(name)

        # TRACE_MARKER: Component retrieval signature (REGISTRY_GET)
        if component:
            logger.debug("component_retrieved", name=name)
        else:
            logger.warning("component_not_found", name=name)

        return component

    def create(self, name: str) -> Optional[BaseComponent]:
        """
        Create a new component instance using registered factory.

        Args:
            name: Component name

        Returns:
            New component instance if factory exists, None otherwise
        """
        factory = self._factories.get(name)
        if not factory:
            logger.warning("factory_not_found", name=name)
            return None

        component = factory()
        self._components[name] = component

        # TRACE_MARKER: Component creation signature (REGISTRY_CREATE)
        logger.info("component_created", name=name)
        return component

    def unregister(self, name: str) -> bool:
        """
        Unregister a component from the registry.

        Args:
            name: Component name

        Returns:
            True if unregistered successfully
        """
        if name in self._components:
            del self._components[name]
            if name in self._factories:
                del self._factories[name]

            # TRACE_MARKER: Unregistration event signature (REGISTRY_UNREGISTER)
            logger.info("component_unregistered", name=name)
            return True
        return False

    def list_components(self) -> Dict[str, str]:
        """
        List all registered components.

        Returns:
            Dictionary mapping component names to their types
        """
        components = {
            name: comp.__class__.__name__
            for name, comp in self._components.items()
        }

        # TRACE_MARKER: Component list signature (REGISTRY_LIST)
        logger.debug("components_listed", count=len(components))
        return components

    def get_signature(self) -> str:
        """
        Get the registry analysis signature.

        TRACE_MARKER: Registry signature verification (REGISTRY_SIGNATURE)

        Returns:
            Signature string identifying this registry instance
        """
        return f"REGISTRY_SIGNATURE-{len(self._components)}-{REGISTRY_NAMESPACE}"


# Global registry instance (singleton pattern)
registry = ComponentRegistry()


def get_registry() -> ComponentRegistry:
    """
    Get the global component registry instance.

    Returns:
        The singleton ComponentRegistry instance
    """
    return registry