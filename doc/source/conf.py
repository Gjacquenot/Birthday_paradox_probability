# Configuration file for the Sphinx documentation builder.
#
# For the full list of built-in configuration values, see the documentation:
# https://www.sphinx-doc.org/en/master/usage/configuration.html

# -- Project information -----------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#project-information

project = 'myproject'
copyright = '2025, GJ'
author = 'GJ'

# -- General configuration ---------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#general-configuration

extensions = []

templates_path = ['_templates']
exclude_patterns = []

language = 'fr'

# -- Options for HTML output -------------------------------------------------
# https://www.sphinx-doc.org/en/master/usage/configuration.html#options-for-html-output

html_theme = 'alabaster'
html_static_path = ['_static']

extensions = [
    'sphinxcontrib.mermaid',
]

language = 'fr'

# Default value (used if nothing overrides it)
mermaid_output_format = 'svg'

def set_mermaid_output_format(app):
    if app.builder.format == 'latex':
        app.config.mermaid_output_format = 'png'
    else:
        app.config.mermaid_output_format = 'svg'
    print(f"[conf.py] Mermaid output format set to: {app.config.mermaid_output_format}")

def setup(app):
    app.connect('builder-inited', set_mermaid_output_format)