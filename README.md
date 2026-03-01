# DeepWiki Analysis Canary

> A deliberately structured pseudo-codebase designed to reverse-engineer how AI systems analyze and understand codebases.

## Purpose

This project is an **analysis canary** - a complex but fake Python project with embedded breadcrumbs and markers that reveal how an AI system breaks down and analyzes code.

## Key Features

- **TRACE MARKERS**: Unique identifiers (e.g., TRACE_001) embedded throughout the codebase
- **Predictable Patterns**: AI-friendly design patterns and naming conventions
- **Clear Entry Points**: Obvious modules that would be first in any analysis
- **Self-Documenting Code**: Comprehensive docstrings and type hints
- **Traceable Call Chains**: Followable execution paths with embedded markers

## Architecture

```
main.py → lifecycle → services → processors → repositories → models
```

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python src/main.py
```

## Project Structure

### Core Layer
- `config/` - Configuration and constants
- `src/core/` - Base classes, registry, and lifecycle management
- `src/models/` - Data models (TRACE_004)

### Service Layer
- `src/services/` - Business logic and orchestration
  - `observation_collector.py` (TRACE_003)
  - `analysis_service.py` - Main analysis entry point
  - `index_service.py` - Search/RAG simulation
  - `metadata_service.py` - Metadata extraction

### Data Layer
- `src/repositories/` - Data access abstractions
- `src/adapters/` - External system adapters (TRACE_005)

### Processing Layer
- `src/processors/` - Chain of processors for data transformation
- `src/parsers/` - Parser factory and concrete implementations

## Trace Markers

| Marker | Location | Purpose |
|--------|----------|---------|
| TRACE_001 | src/core/base.py | Abstract base layer detection |
| TRACE_002 | src/core/lifecycle.py | Bootstrap sequence analysis |
| TRACE_003 | src/services/observation_collector.py | Pattern recognition test |
| TRACE_004 | src/models/document.py | Data model prioritization |
| TRACE_005 | src/adapters/llm_adapter.py | LLM integration detection |

## Design Patterns

1. **Factory Pattern** - `parsers/parser_factory.py`
2. **Repository Pattern** - `repositories/*.py`
3. **Service Layer Pattern** - `services/*.py`
4. **Chain of Responsibility** - `processors/` chain
5. **Dependency Injection** - Throughout the codebase
6. **Registry Pattern** - `core/registry.py`
7. **Adapter Pattern** - `adapters/llm_adapter.py`

## Testing

```bash
pytest tests/
```

## Analysis Script

Run the trace analysis script to see which markers were followed:

```bash
python scripts/trace_analysis.py
```

## License

MIT License - This is a research/analysis tool.