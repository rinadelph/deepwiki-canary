"""
Mock data generator for the DeepWiki Analysis Canary.

This script generates mock documents and test data for the system.
"""

import asyncio
import json
from pathlib import Path
from typing import List, Dict, Any
import sys

sys.path.insert(0, str(Path(__file__).parent.parent / "src"))


async def generate_mock_documents(count: int = 10) -> List[Dict[str, Any]]:
    """
    Generate mock document data.

    Args:
        count: Number of documents to generate

    Returns:
        List of mock document dictionaries
    """
    templates = [
        {
            "title": f"Document {i}",
            "content": f"# Introduction\n\nThis is document {i}.\n\n## Section {i}\n\nContent for section {i}.",
        }
        for i in range(1, count + 1)
    ]

    return [
        {
            "id": f"mock-{i:04d}",
            "title": template["title"],
            "content": template["content"],
        }
        for i, template in enumerate(templates, 1)
    ]


async def main() -> None:
    """Generate and output mock data."""
    print("Generating mock data...")

    documents = await generate_mock_documents(20)

    output_dir = Path("data")
    output_dir.mkdir(exist_ok=True)

    with open(output_dir / "mock_documents.json", "w") as f:
        json.dump(documents, f, indent=2)

    print(f"Generated {len(documents)} mock documents")
    print(f"Saved to: {output_dir / 'mock_documents.json'}")


if __name__ == "__main__":
    asyncio.run(main())