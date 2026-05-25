# llm-hide-openai — User Guide

llm-hide-openai is a plugin for Simon Willison's [llm](https://llm.datasette.io/) CLI tool. It hides all OpenAI models (GPT-4, o1, o3, o4, ChatGPT, etc.) from `llm`.

After installation, OpenAI models no longer appear in `llm models`, tab completion, or anywhere else in model selection.

## Installation

```bash
uv tool install llm-hide-openai
```

or with pip:

```bash
pip install llm-hide-openai
```

The plugin activates automatically via the `llm` entry-point mechanism — no configuration required.

## What happens after installation

- OpenAI models disappear from `llm models` and tab completion.
- If the configured default model was an OpenAI model, `llm` automatically switches to the first remaining model.

## When no models remain

:::{warning}
If **only** OpenAI models were installed, the plugin prints a warning to stderr and leaves the default model unchanged:

```
llm-hide-openai: warning - no models remaining, leaving default unchanged.
```

In this case, at least one non-OpenAI model must be installed, e.g., via another `llm` plugin.
:::

:::{warning}
This project currently has **no test coverage** (Tier 3). Documentation is limited to basic usage.
:::
