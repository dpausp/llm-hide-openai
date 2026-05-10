"""Hide OpenAI models from `llm models` output and handle default model fallback."""

import click
import llm
import llm.default_plugins.openai_models

OPENAI_PREFIXES: tuple[str, ...] = ("gpt-", "o1", "o3", "o4", "chatgpt")


def _is_openai(mwa):
    # Intentional: no public API to detect OpenAI models in llm plugins
    return isinstance(
        mwa.model, llm.default_plugins.openai_models._Shared,  # noqa: SLF001
    )


@llm.hookimpl(trylast=True)
def register_models(register, model_aliases):  # noqa: ARG001
    """Remove OpenAI models from the registry and handle default model fallback.

    Removes all OpenAI models from model_aliases. If the current default
    model was OpenAI, falls back to the first remaining model. Emits a
    warning to stderr if no models remain after removal.
    """
    to_remove = [mwa for mwa in model_aliases if _is_openai(mwa)]
    for mwa in to_remove:
        model_aliases.remove(mwa)

    current_default = llm.get_default_model()
    if current_default.startswith(OPENAI_PREFIXES):
        remaining = [mwa.model.model_id for mwa in model_aliases]
        if remaining:
            llm.set_default_model(remaining[0])
        else:
            click.echo(
                "llm-hide-openai: Warnung - keine Modelle übrig,"
                " Default bleibt unverändert.",
                err=True,
            )
