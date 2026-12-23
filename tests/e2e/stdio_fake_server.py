"""Stdio subprocess server helper running FastMcpServer with FakeAccessibilityAdapter.

Licensed under Apache-2.0.
"""

from __future__ import annotations

import os
import sys
from pathlib import Path

# Ensure project root and src/ are in sys.path
repo_root = Path(__file__).resolve().parent.parent.parent
if str(repo_root / "src") not in sys.path:
    sys.path.insert(0, str(repo_root / "src"))
if str(repo_root) not in sys.path:
    sys.path.insert(0, str(repo_root))

from jit_mcp.server import FastMcpServer
from tests.conftest import FakeAccessibilityAdapter


def main() -> None:
    cache_dir = os.environ.get("JIT_MCP_CACHE_DIR")
    adapter = FakeAccessibilityAdapter()
    server = FastMcpServer(adapter=adapter, cache_dir=cache_dir)
    server.mcp.run(transport="stdio")


if __name__ == "__main__":
    main()
