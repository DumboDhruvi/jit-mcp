# Changelog

All notable changes to `jit-mcp` are documented in this file.
The format follows [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [1.0.0] - 2026-12-21

### Added
- Polished documentation site (`docs/index.html`) for GitHub Pages.
- Environment variable template (`.env.example`) documenting `JIT_MCP_CACHE_DIR`.
- Ruff lint check step in GitHub Actions CI workflow (`.github/workflows/ci.yml`).
- Package metadata classifiers, keywords, and project URLs in `pyproject.toml`.

### Changed
- Bumped package version to `1.0.0` (Production/Stable).
- Updated `README.md` with CI, License, and Python badges, Architecture/Structure overview, and Configuration section.
- Made `test_tc_u_007_accessibility_adapter_protocol_compliance` portable offline by injecting a mocked `Atspi` module when `python3-gi` is absent.
- Applied Ruff lint fixes across `src/` and `tests/` and added per-file ignores for dynamic AT-SPI2 DBus exception handling in `atspi2.py`.

## [0.1.0] - 2026-11-24

### Added
- Initial release of `jit-mcp`: Dynamic Two-Stage Live-Scan + Semantic-Action MCP server for Linux desktop automation via AT-SPI2.
- Core MCP meta-tools: `list_desktop_apps`, `scan_app_ui`, `click_control`, `hover_control`, `set_text`, `toggle_checkbox`, `select_dropdown`, `scroll_control`, `draw_or_drag_path`, `press_shortcut`, `execute_action_batch`, `save_workflow_tool`, and `call_compiled_tool`.
- Dual-view `ScanResult` hiding raw pixel coordinates from LLM context while keeping internal bounds for coordinate fallback.
- Three-tier `SafetyGuardrail` (`safe`, `confirm`, `blocked`) with red-team security fixes (`DEF-001` through `DEF-009`).
- Unit, component, stdio E2E, and GTK3 live E2E test suites.
