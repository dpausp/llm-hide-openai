# llm-hide-openai — Benutzerhandbuch

llm-hide-openai ist ein Plugin für das [llm](https://llm.datasette.io/) CLI-Werkzeug von Simon Willison. Es blendet alle OpenAI-Modelle (GPT-4, o1, o3, o4, ChatGPT usw.) aus `llm` aus.

Nach der Installation erscheinen OpenAI-Modelle nicht mehr in `llm models`, in der Tab-Vervollständigung oder sonstwo in der Modellauswahl.

## Installation

```bash
uv tool install llm-hide-openai
```

oder mit pip:

```bash
pip install llm-hide-openai
```

Das Plugin aktiviert sich automatisch über den `llm`-Entry-Point-Mechanismus — keine Konfiguration nötig.

## Was passiert nach der Installation

- OpenAI-Modelle verschwinden aus `llm models` und der Tab-Vervollständigung.
- War das eingestellte Standardmodell ein OpenAI-Modell, wechselt `llm` automatisch zum ersten verbleibenden Modell.

## Wenn keine Modelle übrig bleiben

:::{warning}
Wenn **ausschließlich** OpenAI-Modelle installiert waren, gibt das Plugin eine Warnung auf stderr aus und lässt das Standardmodell unverändert:

```
llm-hide-openai: Warnung - keine Modelle übrig, Default bleibt unverändert.
```

In diesem Fall muss mindestens ein nicht-OpenAI-Modell installiert werden, z. B. über ein anderes `llm`-Plugin.
:::

:::{warning}
Dieses Projekt hat derzeit **keine Testabdeckung** (Tier 3). Die Dokumentation beschränkt sich auf die grundlegende Nutzung.
:::
