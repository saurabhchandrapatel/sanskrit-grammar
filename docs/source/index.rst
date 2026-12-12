Welcome to Sanskrit Grammar's documentation!
=======================================

Sanskrit Grammar is a Python library for processing and analyzing Sanskrit text. It provides tools for sandhi operations, morphological analysis, and compound word generation.

Features
--------

* Sandhi (संधि) - Rules for combining characters and words
* Morphological Analysis - Analyzing word structure and components
* Compound Word Generation - Creating and analyzing Sanskrit compounds
* Stem Generation - Generating various word forms

Installation
-----------

You can install the package using pip:

.. code-block:: bash

   pip install sanskrit-grammar

Optional features can be installed separately:

.. code-block:: bash

   pip install "sanskrit-grammar[ocr]"    # OCR support
   pip install "sanskrit-grammar[graph]"  # Expression graph rendering
   pip install "sanskrit-grammar[all]"    # All optional features

Dictionary storage
------------------

The SQLite database and optional JSON dictionary are stored in the user's
application data directory by default (for example, ``%LOCALAPPDATA%`` on
Windows, ``~/Library/Application Support`` on macOS, or ``$XDG_DATA_HOME`` on
Linux). Set these environment variables before importing the accessor module
to customize the paths:

* ``SANSKRIT_GRAMMAR_DATA_DIR`` sets the base directory for both files.
* ``SANSKRIT_GRAMMAR_DB_PATH`` overrides the SQLite database path.
* ``SANSKRIT_GRAMMAR_DICTIONARY_PATH`` overrides the JSON dictionary path.

Quick Examples
--------------

.. code-block:: python

   from sanskrit_grammar.sandhi import sandhi_handler
   from sanskrit_grammar.upasarga_pratyaya import add_pratyaya
   
   # Combine two words using sandhi rules
   result = sandhi_handler('राम', 'इति')
   print(result)  # Output: रामेति

   # Add a pratyaya to a root word
   modified_word = add_pratyaya('गम्', 'अ')
   print(modified_word)  # Output: गमा

Contents
--------

.. toctree::
   :maxdepth: 2
   
   modules/sandhi
   modules/sandhi_transformer
   modules/upasarga_pratyaya
   modules/morphological_analyzer
   modules/stem_generator
   modules/ashtadhyayi_simulator
   modules/NNExpression
   modules/morphology
   modules/shabd_roop
   modules/samasa
   modules/sanskrit_hindi_accessor
   modules/sanskrit_lakar

API Reference
------------

.. toctree::
   :maxdepth: 2
   
   api/sandhi
   api/morphological_analyzer
   api/stem_generator
   api/ashtadhyayi_simulator
   api/package

Indices and tables
==================

* :ref:`genindex`
* :ref:`modindex`
* :ref:`search`
