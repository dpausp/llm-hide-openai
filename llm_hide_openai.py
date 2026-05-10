import click
import llm
import llm.default_plugins.openai_models

OPENAI_PREFIXES: tuple[str, ...] = ("gpt-", "o1", "o3", "o4", "chatgpt")


def _is_openai(mwa):
    return isinstance(mwa.model, llm.default_plugins.openai_models._Shared)


@llm.hookimpl(trylast=True)
def register_models(register, model_aliases):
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
