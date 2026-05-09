# Developer Guide

```{warning}
This project has **zero test coverage**. There are no automated tests. Any change to the plugin or its dependency on `llm` internals should be verified manually.
```

## Architecture

The plugin operates through a single `llm` hook — `register_models` — which `llm` calls for every installed plugin during startup. The hook is decorated with `@llm.hookimpl(trylast=True)`, guaranteeing it runs **after** every other `register_models` hook has finished. This ordering is critical: the plugin must see the complete model list, including all OpenAI models that `llm`'s built-in OpenAI plugin registered earlier.

The hook performs a snapshot-then-mutate on the `model_aliases` list. It first collects all items to remove into a separate list, then removes them. This avoids mutating a list while iterating over it — a standard Python safety pattern.

The hook signature receives both `register` and `model_aliases`, but `register` is unused. The plugin only removes models; it never adds any.

## Two-Tier Identification Strategy

OpenAI models are identified through two different mechanisms, each serving a distinct purpose:

**Primary — structural type check for removal**

The `_is_openai` helper checks whether a model's underlying class is `_Shared` from `llm.default_plugins.openai_models`. This is an `isinstance` check against a concrete class, not a string match. It reliably catches every OpenAI model regardless of naming conventions because all OpenAI chat models in `llm` inherit from `_Shared`.

**Secondary — prefix match for default reassignment**

`OPENAI_PREFIXES` is used solely to detect whether the *currently configured default model* is an OpenAI model. This matters because `llm.get_default_model()` returns a model ID string, not a model object, so the structural check cannot apply. The prefix list is a fallback heuristic for this string-only scenario.

```{note}
`OPENAI_PREFIXES` has no role in model removal. Changing it only affects whether the default-model reassignment logic triggers. Model removal always uses the `_Shared` isinstance check.
```

## Known Risks

**Private API dependency**

The structural type check depends on `llm.default_plugins.openai_models._Shared` — a private class with no stability guarantee. If `llm` renames, moves, or removes `_Shared`, the plugin will silently stop hiding OpenAI models (it will not crash; it will simply fail to match).

**German-language warning**

When all models are removed and the default was an OpenAI model, the plugin emits a German-language warning to stderr. This is intentional but may confuse non-German-speaking users.

**No tests**

See the warning above. Changes should be verified by installing the plugin, running `llm models`, and confirming OpenAI models are absent.

## Configuration

The plugin has no runtime configuration. The only integration point is the `pyproject.toml` entry point declaration under `[project.entry-points.llm]`, which `llm` uses to discover plugins at startup.

`OPENAI_PREFIXES` is a module-level constant, not user-configurable. It only matters for the default-model fallback logic described above.
