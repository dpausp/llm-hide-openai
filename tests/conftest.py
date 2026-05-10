"""Shared test infrastructure for llm-hide-openai plugin tests.

Injects mock versions of llm, click, and llm.default_plugins.openai_models
into sys.modules BEFORE the module under test is imported, because
llm_hide_openai.py imports these at the top level and they are not
available in the test environment.
"""

import sys
import types
from unittest.mock import MagicMock

import pytest


# ---------------------------------------------------------------------------
# Module stubs — injected once at collection time
# ---------------------------------------------------------------------------

class _FakeShared:
    """Replacement for llm.default_plugins.openai_models._Shared."""


def _hookimpl(**_kwargs):
    """Stub for llm.hookimpl — returns the decorated function unchanged."""
    def decorator(fn):
        return fn
    return decorator


def _setup_module_stubs():
    """Populate sys.modules with minimal stubs for llm, click, and submodules."""
    # --- llm root module ---
    if "llm" not in sys.modules:
        llm_mod = types.ModuleType("llm")
        llm_mod.hookimpl = _hookimpl
        llm_mod.get_default_model = MagicMock(return_value="nonopenai-model")
        llm_mod.set_default_model = MagicMock()
        sys.modules["llm"] = llm_mod

    # --- llm.default_plugins package ---
    if "llm.default_plugins" not in sys.modules:
        dp_mod = types.ModuleType("llm.default_plugins")
        sys.modules["llm.default_plugins"] = dp_mod
        # Attach to parent so `import llm.default_plugins` works
        sys.modules["llm"].default_plugins = dp_mod  # type: ignore[attr-defined]

    # --- llm.default_plugins.openai_models ---
    if "llm.default_plugins.openai_models" not in sys.modules:
        om_mod = types.ModuleType("llm.default_plugins.openai_models")
        om_mod._Shared = _FakeShared  # noqa: SLF001
        sys.modules["llm.default_plugins.openai_models"] = om_mod
        sys.modules["llm"].default_plugins.openai_models = om_mod  # type: ignore[attr-defined]

    # --- click ---
    if "click" not in sys.modules:
        click_mod = types.ModuleType("click")
        click_mod.echo = MagicMock()
        sys.modules["click"] = click_mod


# Run stub injection at import time, before any test module is collected
_setup_module_stubs()


# ---------------------------------------------------------------------------
# Fixtures
# ---------------------------------------------------------------------------


@pytest.fixture()
def fake_shared_class():
    """The _FakeShared class injected into the openai_models stub.

    Use this to create model instances that _is_openai recognises as OpenAI.
    """
    return _FakeShared


@pytest.fixture()
def make_mwa(fake_shared_class):
    """Factory fixture that creates fake ModelWithAlias objects.

    Each returned object has:
      - ``.model.model_id``  — the given model_id string
      - ``.model`` is an instance of _FakeShared when ``openai=True``
    """

    def _make(model_id: str, *, openai: bool = False):
        class _MWA:
            def __init__(self):
                if openai:
                    self.model = fake_shared_class()
                else:
                    self.model = types.SimpleNamespace(model_id=model_id)
                if openai:
                    self.model.model_id = model_id

        return _MWA()

    return _make


@pytest.fixture()
def mock_llm():
    """Patch llm.get_default_model and llm.set_default_model for test control."""
    import llm as _llm  # the stub module

    orig_get = _llm.get_default_model
    orig_set = _llm.set_default_model
    _llm.get_default_model = MagicMock(return_value="nonopenai-model")
    _llm.set_default_model = MagicMock()
    yield _llm
    _llm.get_default_model = orig_get
    _llm.set_default_model = orig_set


@pytest.fixture()
def mock_click_echo():
    """Patch click.echo so tests can capture stderr output."""
    import click as _click  # the stub module

    orig = _click.echo
    _click.echo = MagicMock()
    yield _click.echo
    _click.echo = orig
