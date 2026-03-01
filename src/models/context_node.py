"""
Context node model representing graph nodes in the knowledge graph.

This module defines the structure for graph nodes that represent
entities, concepts, and relationships in the analysis system.
"""

from enum import Enum
from datetime import datetime
from typing import Dict, Any, Optional, List, Set
from pydantic import BaseModel, Field
import structlog


logger = structlog.get_logger(__name__)


class NodeType(str, Enum):
    """Types of context nodes in the knowledge graph."""

    ENTITY = "entity"
    CONCEPT = "concept"
    DOCUMENT = "document"
    SECTION = "section"
    REFERENCE = "reference"


class NodeRelation(BaseModel):
    """
    Relationship between two context nodes.

    TRACE_MARKER: Relation model detection (TRACE: GRAPH_001)
    """

    source_id: str
    target_id: str
    relation_type: str
    weight: float = Field(default=1.0)
    metadata: Dict[str, Any] = Field(default_factory=dict)


class ContextNode(BaseModel):
    """
    Node in the knowledge graph representing an entity or concept.

    TRACE_MARKER: Graph node detection (TRACE: GRAPH_002)
    """

    node_id: str = Field(..., description="Unique node identifier")
    node_type: NodeType
    label: str = Field(..., description="Human-readable label")
    properties: Dict[str, Any] = Field(default_factory=dict)

    # Graph structure
    parent_id: Optional[str] = None
    children_ids: Set[str] = Field(default_factory=set)
    relations: List[NodeRelation] = Field(default_factory=list)

    # Metadata
    created_at: datetime = Field(default_factory=datetime.utcnow)
    updated_at: Optional[datetime] = None
    confidence: float = Field(default=1.0, ge=0.0, le=1.0)

    # TRACE_MARKER: Node signature (TRACE: GRAPH_003)
    trace_signature: str = f"NODE_{NodeType.ENTITY}"

    def add_child(self, child_id: str) -> None:
        """Add a child node ID."""
        self.children_ids.add(child_id)

    def add_relation(self, relation: NodeRelation) -> None:
        """Add a relation to this node."""
        self.relations.append(relation)