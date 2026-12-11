# Configuration file for the Sphinx documentation builder.

# -- Project information -----------------------------------------------------
from pathlib import Path

project = 'Sanskrit Grammar'
copyright = '2025, Saurabh Patel'
author = 'Saurabh Patel'
version = (Path(__file__).resolve().parents[2] / 'VERSION').read_text(encoding='utf-8').strip()
release = version

# -- General configuration ---------------------------------------------------
extensions = [
    'sphinx.ext.autodoc',
    'sphinx.ext.napoleon',
    'sphinx.ext.viewcode',
    'sphinx.ext.intersphinx',
    'sphinx.ext.todo',
]

templates_path = ['_templates']
exclude_patterns = []

# -- Options for HTML output -------------------------------------------------
html_theme = 'sphinx_rtd_theme'

# -- Extension configuration ------------------------------------------------
autodoc_member_order = 'bysource'
autodoc_typehints = 'description'
napoleon_google_docstring = True
napoleon_numpy_docstring = True
napoleon_include_init_with_doc = True

# -- Options for intersphinx extension ---------------------------------------
intersphinx_mapping = {
    'python': ('https://docs.python.org/3', None),
}
