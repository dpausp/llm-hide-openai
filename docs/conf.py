import os
import sys

sys.path.insert(0, os.path.abspath(".."))

# Project information
project = "llm-hide-openai"
copyright = "2026"  # noqa: A001
author = ""

# Extensions
extensions = [
    "myst_parser",
    "autoapi.extension",
    "sphinx.ext.viewcode",
    "sphinx_autodoc_typehints",
    "sphinx_copybutton",
    "sphinx_design",
    "sphinx.ext.todo",
]

# MyST config
source_suffix = {".md": "markdown", ".rst": "restructuredtext"}
myst_enable_extensions = [
    "colon_fence",
    "deflist",
    "fieldlist",
    "tasklist",
]
myst_heading_anchors = 3

# autoapi config — source is at project root
autoapi_type = "python"
autoapi_dirs = [".."]
autoapi_file_patterns = ["*.py"]
autoapi_ignore = ["*/.venv/*", "*/docs/*", "*/.*", "*/.git/*", "*/__pycache__/*"]
autoapi_generate_api_docs = True
autoapi_add_toctree_entry = True
autoapi_options = [
    "members",
    "undoc-members",
    "show-inheritance",
    "show-module-summary",
]
autoapi_keep_files = True


def autoapi_skip_member(_app, _what, name, _obj, skip, _options):
    if name.startswith("_"):
        return True
    if "Test" in name:
        return True
    return skip


def setup(app):
    app.connect("autoapi-skip-member", autoapi_skip_member)


# Type hints presentation
autodoc_typehints = "description"

# Theme
html_theme = "furo"
html_title = "llm-hide-openai"

# Copy button
copybutton_prompt_text = r">>> |\.\.\. |\$ |In \[\d*\]: | "
copybutton_prompt_is_regexp = True

# TODOs visible
todo_include_todos = True
