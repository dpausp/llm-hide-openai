# llm-hide-openai

Removes all OpenAI models from `llm models` output.

## What it does

After installation, OpenAI models (gpt-\*, o1, o3, o4, chatgpt) no longer appear in `llm models`. The plugin intercepts model registration and removes them before they are listed.

## Installation

```
llm install llm-hide-openai
```

Or with uv:

```
uv pip install llm-hide-openai
```

## How it works

The plugin uses llm's hook system (`@llm.hookimpl(trylast=True)`) to intercept `register_models`. After all models are registered, it removes any model backed by OpenAI's shared infrastructure (`llm.default_plugins.openai_models._Shared`).

## Default model behavior

If your default model is an OpenAI model, the plugin switches the default to the first remaining non-OpenAI model. If no models are left after removal, it prints a warning to stderr and leaves the default unchanged.
