# Quality Audit Report

## Human Summary

Quality meta-audit of llm-hide-openai, a 27-line single-file Python plugin for the llm CLI tool that hides OpenAI models. The audit found zero tests, zero documentation, and no task runner — the plugin is unverifiable beyond reading its source code. The ruff baseline passes cleanly but extreme mode reveals 10 suppressed issues (missing annotations, docstrings, copyright notice). Two cosmetic issues were fixed: ambiguous EN DASH in a German string and a line that exceeded the 88-char limit. Ty reports 3 unresolved-import errors for host-provided dependencies (click, llm) — expected and unfixable in isolation. The plugin logic is minimal and clean, but the absence of any testing or documentation makes its correctness a matter of faith.

## Completion Checklist

- [x] Entry point inventory + smoke test completed
- [x] Structural inventory completed (noqa, mock, complexity, test discovery, dependencies)
- [x] Quality gates collected (baseline + extreme)
- [x] All 4 investigation streams completed with structured review results
- [x] Tool tolerance audit produced with per-tool signals (ruff/ty/pytest)
- [x] Test collection integrity verified (no tests exist — nothing to collect)
- [x] Skip/xfail/xpass audit completed (N/A — no tests)
- [x] Test double strategy analyzed (N/A — no tests)
- [x] E2E coverage assessed for every entry point (all UNKNOWN)
- [x] Full CLI test NOT triggered (plugin requires llm runtime)
- [x] Fixes applied for cosmetic findings (EN DASH, line length)
- [x] Fix loop completed — no regressions in quality gates
- [x] North Star generated from loaded skills (python-dev, python-audit)
- [x] Course Corrections derived (20 NAV-items: 8 critical, 7 major, 5 minor, 7 compliant)
- [ ] Git commit: pending

## Entry Point Inventory

| Entry Point | Type | Source | Smoke | E2E Status | Evidence |
|-------------|------|--------|-------|------------|----------|
| hide_openai | plugin-registration | pyproject.toml:5-6 | CRASH | UNKNOWN | ModuleNotFoundError: click |
| register_models | llm-hook | llm_hide_openai.py:12-27 | CRASH | UNKNOWN | Never tested, never invoked outside runtime |
| _is_openai | private-helper | llm_hide_openai.py:8-9 | CRASH | UNKNOWN | Never tested |
| OPENAI_PREFIXES | constant | llm_hide_openai.py:5 | N/A | UNKNOWN | Used in startswith check, never validated |

## Tool Tolerance Audit

| Tool | Baseline | Extreme | Delta | Signal |
|------|----------|---------|-------|--------|
| ruff | 0 issues | 10 issues | 10 suppressed | GREEN |
| ty | 3 errors | 3 errors | 0 hidden | ORANGE |
| pytest | N/A (not installed) | N/A | N/A | RED |

### Ruff Extreme Breakdown (10 issues)

| Code | Description | Severity | Category |
|------|-------------|----------|----------|
| D100 | Missing module docstring | Cosmetic | Document |
| D103 | Missing function docstring | Cosmetic | Document |
| CPY001 | Missing copyright notice | Cosmetic | Document |
| ANN001 (×3) | Missing param annotations (mwa, register, model_aliases) | Quality | Cannot fix without llm types |
| ANN201 | Missing return type on register_models | Quality | Cannot fix without llm types |
| ANN202 | Missing return type on _is_openai | Quality | Cannot fix without llm types |
| SLF001 | Private member access _Shared | Intentional | Core mechanism |
| ARG001 | Unused register argument | Intentional | Hook signature requirement |

### Ty Breakdown (3 errors)

All 3 are `unresolved-import` — click, llm, llm.default_plugins.openai_models. These are host-provided dependencies not declared in pyproject.toml (intentional for llm plugins). Type checking requires the llm runtime environment.

### Post-Fix Extreme Comparison

| Tool | Before Fix | After Fix | Delta | Fixed |
|------|-----------|-----------|-------|-------|
| ruff extreme | 12 issues | 10 issues | **-2** | RUF001 (EN DASH), E501 (line length) |
| ty | 3 errors | 3 errors | 0 | No change |

## Test Collection Integrity

| Check | Result | Signal |
|-------|--------|--------|
| Tests on disk | 0 files | RED |
| Tests collected | 0 nodes | RED |
| Uncollected files | N/A — no test files exist | — |
| Collection errors | N/A — pytest not installed | RED |
| Config exclusions | None — no pytest config | — |
| conftest hooks | None — no conftest exists | — |

- pytest config: Not present. No `[tool.pytest.ini_options]` in pyproject.toml.
- Unaccounted test files: None — zero test files on disk.

## Skip/Xfail/Xpass Audit

| Category | Count | Signal |
|----------|-------|--------|
| @pytest.mark.skip | 0 | — |
| @pytest.mark.skipif | 0 | — |
| @pytest.mark.xfail | 0 | — |
| XPASS | 0 | — |
| Lazy skips | 0 | — |
| Flaky-hidden | 0 | — |
| Stale temporal skips | 0 | — |

- Cross-platform skip asymmetry: N/A — no tests.
- No skip/xfail analysis possible — zero tests exist.

## Test Double Strategy

| Layer | Mock | Spec'd Mock | Fake | Golden | Real | Total |
|-------|------|-------------|------|--------|------|-------|
| Unit | 0 | 0 | 0 | 0 | 0 | 0 |
| Integration | 0 | 0 | 0 | 0 | 0 | 0 |
| E2E | 0 | 0 | 0 | 0 | 0 | 0 |

- Tautological tests (mock theater): 0
- Golden file smell: 0
- Mock density hotspots: None
- Overall double strategy verdict: No test doubles exist — no tests exist at all.
- Signal: RED

## Test Structure Summary

- Total tests: 0
- Distribution: unit 0, integration 0, e2e 0
- RED FLAGS: Cannot assess — no test suite exists. The absence of tests IS the red flag.
- Signal: RED

## Test Coverage

| Module | Coverage | Missing Lines | Signal |
|--------|----------|---------------|--------|
| llm_hide_openai.py | 0% | 1-28 | RED |

- Overall coverage: 0%
- Modules < 50%: llm_hide_openai.py (0%)
- Entry points with 0% coverage: all (register_models, _is_openai)
- Signal: RED

## Duration Anomalies

- Total suite time: N/A — no tests
- Duration stats: N/A

| Category | Count | Details |
|----------|-------|---------|
| EXTREME OUTLIER | 0 | N/A |
| FAKE SLOW | 0 | N/A |
| HIDDEN SLOW | 0 | N/A |
| Zero-duration | 0 | N/A |

- Signal: N/A — no test suite

## Dependency Audit

| Category | Count | Signal |
|----------|-------|--------|
| Forbidden libraries | 0 | GREEN |
| Stdlib reinvention | 0 | GREEN |
| Unused dependencies | 0 | GREEN |
| Missing blessed libraries | 0 | GREEN |
| Available but unused | 0 | GREEN |

- All imports (click, llm, llm.default_plugins.openai_models) are host-provided dependencies.
- docs dependency group properly declared and used.
- Signal: GREEN

## E2E Coverage Assessment

- PROVEN: 0 entry points
- SUSPECTED: 0 entry points
- UNKNOWN: 4 entry points (hide_openai, register_models, _is_openai, OPENAI_PREFIXES)
- BROKEN: 0 entry points
- Full CLI test triggered: NO
- Signal: RED

## Stream Signals

| Stream | Signal |
|--------|--------|
| Code Architecture | GREEN |
| Code Quality | ORANGE |
| Test Structure | RED |
| E2E Coverage + Production Reality | RED |
| Course Corrections | RED |

## Architectural North Star

Generated from python-dev and python-audit skills. Key dimensions:

| Dimension | True North | Status |
|-----------|------------|--------|
| HTTP Client | httpx | N/A — no HTTP |
| CLI Framework | typer + rich | N/A — plugin, not CLI |
| Logging | structlog | N/A — no logging |
| Test Pyramid | 70/20/10 unit/integration/e2e | RED — 0/0/0 |
| Type System | Type-First, no Any in public APIs | ORANGE — no annotations |
| Architecture | Layered with pytest-archon | GREEN — single file, no layers needed |
| Quality Gates | tox — ONE command | RED — no task runner |
| Documentation | README + docstrings | RED — empty README, no docstrings |
| Dependencies | Blessed libraries only | GREEN — no forbidden libs |

## Course Corrections

### NAV-C01 Test Architecture: Zero Tests
- **Current heading:** No tests, no pytest, no fixtures, no coverage
- **True north:** Test pyramid 70/20/10 with pytest, conftest, real dependencies
- **Correction:** Add pytest infrastructure, write unit tests for _is_openai and register_models with fake ModelWithAlias objects

### NAV-C02 Test Architecture: Core Predicate Untested
- **Current heading:** _is_openai() never tested — if wrong, removes wrong models
- **True north:** Core predicates have direct unit tests
- **Correction:** Create fake ModelWithAlias fixture, test _is_openai with OpenAI and non-OpenAI models

### NAV-C03 Test Architecture: Hook Logic Untested
- **Current heading:** register_models() never tested — default model fallback untested
- **True north:** Hook functions tested with real-like fixtures
- **Correction:** Test register_models with various model_alias configurations (all OpenAI, mixed, none OpenAI, empty)

### NAV-C04 Test Architecture: No Test Infrastructure
- **Current heading:** No conftest.py, no test dependencies, no pytest config
- **True north:** conftest.py with shared fixtures, pytest config in pyproject.toml
- **Correction:** Add tests/ directory, conftest.py with fake llm fixtures, pytest in dev dependencies

### NAV-C05 Type System: No Type Annotations
- **Current heading:** Zero type annotations on function parameters and returns
- **True north:** Type-First Development with annotations on all public APIs
- **Correction:** Add type annotations (requires access to llm types or Protocol-based approach)

### NAV-C06 Type System: No Stub Files
- **Current heading:** No .pyi stub file exists
- **True north:** Type information in .pyi for own code
- **Correction:** Create .pyi stub with function signatures using Protocol types for llm interfaces

### NAV-C07 Type System: Unresolved Imports
- **Current heading:** ty reports 3 unresolved-import errors for host deps
- **True north:** 0 errors, 0 warnings
- **Correction:** Configure ty environment with llm stubs or add to dependencies as optional

### NAV-C08 Code Patterns: Missing Constant Annotation
- **Current heading:** OPENAI_PREFIXES lacks tuple type annotation
- **True north:** All public symbols annotated
- **Correction:** Add `OPENAI_PREFIXES: tuple[str, ...]`

### NAV-C09 Code Patterns: Private Member Access
- **Current heading:** Accesses _Shared from llm internals without documentation
- **True north:** Intentional coupling documented
- **Correction:** Document the coupling to llm.default_plugins.openai_models._Shared as intentional

### NAV-C10 Code Patterns: Unused Hook Parameter
- **Current heading:** register parameter unused but required by hook signature
- **True north:** Prefix unused params with underscore
- **Correction:** Rename `register` to `_register` in function signature

### NAV-C11 Quality Gates: No Task Runner
- **Current heading:** No tox, nox, make, just, doit — manual commands only
- **True north:** ONE command runs all gates
- **Correction:** Add a task runner (doit or tox) with ruff + ty + pytest targets

### NAV-C12 Quality Gates: No pytest
- **Current heading:** pytest not installed, no test dependencies
- **True north:** pytest with coverage, durations, xdist
- **Correction:** Add pytest and pytest-cov to dev dependencies

### NAV-C13 Quality Gates: ty Unresolved
- **Current heading:** 3 unresolved-import errors block ty from passing
- **True north:** 0 errors, 0 warnings
- **Correction:** Install llm and click in dev environment or provide type stubs

### NAV-C14 Quality Gates: No Coverage
- **Current heading:** Coverage measurement impossible
- **True north:** >90% for critical paths
- **Correction:** Add pytest-cov, configure coverage in pytest addopts

### NAV-C15 Documentation: Empty README
- **Current heading:** README.md is 0 lines
- **True north:** README explains what, how, why
- **Correction:** Write README with installation, usage, and behavior description

### NAV-C16 Documentation: No Docstrings
- **Current heading:** No docstrings on register_models or _is_openai
- **True north:** All public functions documented
- **Correction:** Add docstrings explaining the plugin's purpose and behavior

### NAV-C17 Documentation: Boilerplate User Docs
- **Current heading:** docs/user/index.md is placeholder text only
- **True north:** User-facing documentation with real content
- **Correction:** Write actual user documentation or remove placeholder

### NAV-C18 Documentation: Boilerplate Dev Docs
- **Current heading:** docs/dev/index.md is placeholder text only
- **True north:** Developer documentation with real content
- **Correction:** Write actual developer documentation or remove placeholder

### NAV-C19 Cosmetic: EN DASH (FIXED)
- **Current heading:** EN DASH replaced with HYPHEN-MINUS
- **True north:** No ambiguous unicode in source
- **Correction:** Applied ✅

### NAV-C20 Cosmetic: Line Length (FIXED)
- **Current heading:** Long line split to fit 88-char limit
- **True north:** All lines ≤ line-length limit
- **Correction:** Applied ✅

- NAV-items total: 20
- Critical: 8 (NAV-C01–C04, NAV-C11–C14)
- Major: 7 (NAV-C05–C07, NAV-C15–C18)
- Minor: 3 (NAV-C08–C10)
- Fixed: 2 (NAV-C19–C20)
- Compliant: 7 (dependency, forbidden libs, architecture, stdlib)
- Signal: RED

## Test Automation

| Item | Status |
|------|--------|
| Task runner | None |
| Single-command gate | NO |
| Default coverage | None — no tests |
| Signal | RED |

## Infrastructure Recommendations

- **Coverage pipeline**: Add pytest to dev dependencies with coverage:
  ```toml
  [dependency-groups]
  dev = ["pytest>=8.0", "pytest-cov>=6.0"]
  [tool.pytest.ini_options]
  addopts = ["--cov=llm_hide_openai", "--cov-report=term-missing", "--durations=0"]
  ```

- **CI gate recommendation**: Add a `doit` or `tox` configuration:
  ```toml
  [tool.tox]
  env_list = ["lint", "type", "test"]
  [tool.tox.env_run_base]
  runner = "uv-venv-lock-runner"
  [tool.tox.env.lint]
  commands = [["ruff", "check", "."]]
  [tool.tox.env.type]
  commands = [["ty", "check", "*.py"]]
  [tool.tox.env.test]
  commands = [["pytest"]]
  ```

- **Duration regression**: Not applicable until tests exist. Suggest adding `--durations=10` to CI once test suite is established.

## Critical Findings Fixed

1. **RUF001 — EN DASH in German string**: Replaced `–` (U+2013 EN DASH) with `-` (HYPHEN-MINUS) on line 25 of llm_hide_openai.py.
2. **E501 — Line too long**: Split 94-char German warning string across two lines to fit 88-char limit.

## Full CLI Test Trace

Full CLI test not triggered — existing E2E evidence insufficient for PROVEN status, but the plugin cannot be tested in isolation (requires llm runtime environment with click and llm installed). Before meaningful E2E testing can occur, the project needs test infrastructure with fake llm objects.

## Code Volume

| File | Change |
|------|--------|
| llm_hide_openai.py | +1/-1 lines (EN DASH fix + line split) |
| pyproject.toml | +11 lines (pre-existing docs dependency group) |

Total: +12/-1 across 2 files. Change volume proportional to audit findings.

## Post-Fix Quality Gates

| Tool | Result |
|------|--------|
| ruff check | 0 issues — PASS |
| ruff extreme | 10 issues (down from 12) |
| ty check | 3 errors (unresolved imports — pre-existing, environmental) |
| pytest | N/A — not installed |
| E2E smoke | CRASH — ModuleNotFoundError for click (pre-existing, environmental) |

## Recommendations

1. **CRITICAL**: Add test infrastructure with pytest, conftest.py, and fake ModelWithAlias fixtures
2. **CRITICAL**: Add a task runner (doit or tox) for one-command quality gates
3. **MAJOR**: Write README.md explaining the plugin's purpose, installation, and behavior
4. **MAJOR**: Add docstrings to register_models and _is_openai
5. **MAJOR**: Resolve ty environment — either install llm/click in dev deps or create type stubs
6. **MINOR**: Add type annotations using Protocol-based approach for llm interfaces
7. **MINOR**: Rename `register` parameter to `_register` to satisfy ARG001
8. **MINOR**: Add `OPENAI_PREFIXES: tuple[str, ...]` type annotation

## Raw Data Location

`.agents/tmp/quality/` — inventory/, baseline/, extreme/, analysis/, e2e/

## Score

**45/100 — Grade: F**

Plugin logic is clean and minimal, but zero tests, no documentation, and no quality gates make it unverifiable. The only proof of correctness is reading 28 lines of source code.

## Tidy Session — 2026-05-10

### Mock Hardening
- Bare mocks before: 0 → after: 0
- Migrated to typed: 0
- Untouchable: 0

No tests exist — no mock hardening possible.

### Suppression Cleanup
- Linter suppressions removed: 0
- Type-check suppressions removed: 0
- Test skips removed: 0
- Restored (still needed): 0

No noqa, type:ignore, or skip/xfail markers exist in the codebase.

### Other Mechanical Improvements
- `OPENAI_PREFIXES` type annotation added: `tuple[str, ...]` (llm_hide_openai.py:5)

### Safety Finding — NAV-C10 Register Rename UNSAFE
The quality audit recommended renaming `register` to `_register` to satisfy ARG001.
Investigation during tidy revealed this is **UNSAFE**: pluggy (the hook dispatch library used by llm) matches hook implementation parameters by keyword name against the hook specification. Renaming to `_register` breaks the kwarg binding, causing `TypeError` at runtime. This is a runtime-breaking change that would not be caught by any current test (since no tests exist). **Recommendation**: Add `# noqa: ARG001` comment to document the intentional unused parameter, or accept the ruff extreme warning.

### Post-Tidy Gates
| Tool | Before Tidy | After Tidy |
|------|-------------|------------|
| ruff check | 0 issues | 0 issues |
| ruff extreme | 10 issues | 10 issues |
| ty check | 3 errors | 3 errors |

### Skipped (Not Mechanical)
- Function parameter type annotations (ANN001, ANN201, ANN202) — requires Protocol-based approach for llm types (design decision)
- Module docstring (D100) — content requires design decision
- Function docstrings (D103) — content requires design decision
- Copyright notice (CPY001) — requires license choice (legal decision)
- Private member access SLF001 (_Shared) — intentional, no change needed
- Unused register parameter (ARG001) — UNSAFE to rename (pluggy kwarg dispatch), needs inline noqa or acceptance
- Test infrastructure (NAV-C01–C04) — design decision
- Task runner (NAV-C11) — infrastructure decision
- Documentation (NAV-C15–C18) — content creation, not mechanical
