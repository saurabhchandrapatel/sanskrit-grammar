Śabdarūpa Declension
====================

The ``sanskrit_grammar.shabd_roop`` module generates complete eight-case,
three-number tables for three common nominal patterns: masculine a-stems,
feminine ā-stems, and neuter a-stems.

.. code-block:: python

   from sanskrit_grammar.shabd_roop import Linga, generate_shabd_roop

   forms = generate_shabd_roop("बालक", Linga.PULLINGA)
   print(forms["तृतीया"]["एकवचन"])
   # बालकेन

Pass masculine and neuter stems without a final virama (such as ``बालक`` or
``फल``); pass feminine ā-stems with their final ``ा`` (such as ``लता``).
Vocative cells include ``हे`` and an exclamation mark. Ṇatva is applied to
the instrumental singular and genitive plural endings when the stem triggers it,
as in रामेण and रामाणाम्. Other stem classes and irregular paradigms are not
covered by this initial engine.

.. automodule:: sanskrit_grammar.shabd_roop
   :members:
