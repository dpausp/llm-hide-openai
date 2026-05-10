"""Unit tests for llm_hide_openai — _is_openai and register_models."""

from unittest.mock import MagicMock

import llm_hide_openai


# ---------------------------------------------------------------------------
# _is_openai
# ---------------------------------------------------------------------------


def test_is_openai_true_for_openai_model(make_mwa):
    mwa = make_mwa("gpt-4o", openai=True)
    assert llm_hide_openai._is_openai(mwa) is True


def test_is_openai_false_for_non_openai_model(make_mwa):
    mwa = make_mwa("claude-3", openai=False)
    assert llm_hide_openai._is_openai(mwa) is False


# ---------------------------------------------------------------------------
# register_models — removal behaviour
# ---------------------------------------------------------------------------


def test_register_models_removes_all_openai(make_mwa):
    aliases = [make_mwa("gpt-4o", openai=True), make_mwa("o1-mini", openai=True)]
    llm_hide_openai.register_models(register=MagicMock(), model_aliases=aliases)
    assert aliases == []


def test_register_models_removes_only_openai(make_mwa):
    openai_mwa = make_mwa("gpt-4o", openai=True)
    other_mwa = make_mwa("claude-3", openai=False)
    aliases = [openai_mwa, other_mwa]
    llm_hide_openai.register_models(register=MagicMock(), model_aliases=aliases)
    assert aliases == [other_mwa]


def test_register_models_noop_when_no_openai(make_mwa):
    mwa = make_mwa("claude-3", openai=False)
    aliases = [mwa]
    llm_hide_openai.register_models(register=MagicMock(), model_aliases=aliases)
    assert aliases == [mwa]


def test_register_models_noop_when_empty():
    aliases: list = []
    llm_hide_openai.register_models(register=MagicMock(), model_aliases=aliases)
    assert aliases == []


# ---------------------------------------------------------------------------
# register_models — default model fallback
# ---------------------------------------------------------------------------


def test_register_models_switches_default_when_openai(make_mwa, mock_llm):
    mock_llm.get_default_model.return_value = "gpt-4o"
    remaining = make_mwa("claude-3", openai=False)
    aliases = [make_mwa("gpt-4o", openai=True), remaining]
    llm_hide_openai.register_models(register=MagicMock(), model_aliases=aliases)
    mock_llm.set_default_model.assert_called_once_with("claude-3")


def test_register_models_warns_when_no_remaining(make_mwa, mock_llm, mock_click_echo):
    mock_llm.get_default_model.return_value = "gpt-4o"
    aliases = [make_mwa("gpt-4o", openai=True)]
    llm_hide_openai.register_models(register=MagicMock(), model_aliases=aliases)
    mock_click_echo.assert_called_once()
    call_args = mock_click_echo.call_args
    assert call_args.kwargs.get("err") is True or (len(call_args.args) > 1 and call_args.args[1] is True)


def test_register_models_no_default_change_when_nonopenai(make_mwa, mock_llm):
    mock_llm.get_default_model.return_value = "claude-3"
    aliases = [make_mwa("gpt-4o", openai=True), make_mwa("claude-3", openai=False)]
    llm_hide_openai.register_models(register=MagicMock(), model_aliases=aliases)
    mock_llm.set_default_model.assert_not_called()
