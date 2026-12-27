from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

project = 'django_cityloc_pkg_bsia0831'
author = 'Sia Baek'
release = '0.0.1'
extensions = ['sphinx.ext.autodoc']
exclude_patterns = ['_build', 'Thumbs.db', '.DS_Store']
html_theme = 'alabaster'
