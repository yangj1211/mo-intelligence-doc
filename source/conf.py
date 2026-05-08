project = "MatrixOne Intelligence"
author = "MatrixOne"
copyright = "2026, MatrixOne"
language = "zh_CN"

extensions = [
    "myst_parser",
    "sphinx_copybutton",
    "sphinx_design",
]

myst_enable_extensions = [
    "colon_fence",
    "deflist",
    "attrs_block",
    "tasklist",
]

source_suffix = {
    ".md": "markdown",
    ".rst": "restructuredtext",
}

exclude_patterns = ["_build", "Thumbs.db", ".DS_Store"]

suppress_warnings = [
    "misc.highlighting_failure",
]

html_theme = "furo"
html_title = "MatrixOne Intelligence 文档"
html_static_path = ["_static"]
html_css_files = ["css/custom.css"]
html_js_files = ["js/assistant.js", "js/lang-switcher.js"]

html_show_sourcelink = False
html_copy_source = False

html_theme_options = {
    "light_css_variables": {
        "color-brand-primary": "#004af0",
        "color-brand-content": "#004af0",
    },
    "dark_css_variables": {
        "color-brand-primary": "#6b8cff",
        "color-brand-content": "#6b8cff",
    },
    "sidebar_hide_name": False,
}
