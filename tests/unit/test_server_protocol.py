"""Unit tests for production FastMcpServer protocol behavior."""

from __future__ import annotations

from pathlib import Path

from jit_mcp.server import FastMcpServer
from tests.conftest import FakeAccessibilityAdapter


def test_server_advertises_tools_list_changed_capability(tmp_path: Path) -> None:
    """Production FastMcpServer must advertise tools.listChanged without monkey-patching."""
    server = FastMcpServer(adapter=FakeAccessibilityAdapter(), cache_dir=tmp_path)
    init_opts = server.mcp._lowlevel_server.create_initialization_options()
    assert init_opts.capabilities.tools is not None
    assert init_opts.capabilities.tools.list_changed is True


def test_dynamic_workflow_tool_exposes_real_schema_without_kwargs(tmp_path: Path) -> None:
    """Saved workflow tools must expose typed parameters and optional confirmed flag."""
    server = FastMcpServer(adapter=FakeAccessibilityAdapter(), cache_dir=tmp_path)
    steps = [
        {"action": "click", "control_id_or_name": "New Tab"},
        {"action": "set_text", "control_id_or_name": "Text Area", "value": "{note_text}"},
    ]
    res = server.save_workflow_tool(
        app_id="org.gnome.TextEditor",
        tool_name="write_note",
        steps=steps,
        intent="create a note",
    )
    reg_name = res["tool_name"]
    tool = server.mcp._tool_manager.get_tool(reg_name)
    assert tool is not None
    schema = tool.parameters
    props = schema.get("properties", {})
    required = schema.get("required", [])
    assert "kwargs" not in props
    assert "kwargs" not in required
    assert "confirmed" in props
    assert "confirmed" not in required


def test_resaving_workflow_tool_replaces_existing_registration(tmp_path: Path) -> None:
    """Re-saving the same workflow tool name must cleanly replace the registered tool."""
    server = FastMcpServer(adapter=FakeAccessibilityAdapter(), cache_dir=tmp_path)
    steps = [{"action": "click", "control_id_or_name": "1"}]

    first = server.save_workflow_tool(
        app_id="calculator",
        tool_name="press_one",
        steps=steps,
        intent="click button one",
    )
    second = server.save_workflow_tool(
        app_id="calculator",
        tool_name="press_one",
        steps=steps,
        intent="click button one again",
    )
    assert first["tool_name"] == second["tool_name"]
    tool = server.mcp._tool_manager.get_tool(second["tool_name"])
    assert tool is not None
    assert "again" in (tool.description or "")
