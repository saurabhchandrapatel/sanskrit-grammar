import builtins
import subprocess
import sys
import unittest
from pathlib import Path
from unittest.mock import patch

from sanskrit_grammar import ocr_text_reaction
from sanskrit_grammar.NNExpression import render_graph


class TestOptionalDependencies(unittest.TestCase):
    def test_core_imports_without_optional_dependencies(self):
        script = """
import importlib.abc
import sys

class BlockOptionalDependencies(importlib.abc.MetaPathFinder):
    def find_spec(self, fullname, path=None, target=None):
        if fullname.split('.')[0] in {'PIL', 'matplotlib', 'networkx', 'pytesseract'}:
            raise ModuleNotFoundError(fullname)

sys.meta_path.insert(0, BlockOptionalDependencies())
import sanskrit_grammar
from sanskrit_grammar.NNExpression import segment_nn_expression
from sanskrit_grammar.sandhi import sandhi_handler

assert sandhi_handler('राम', 'इति') == 'रामेति'
assert segment_nn_expression('धर्म')[1] == ['धर्म']
"""
        subprocess.run(
            [sys.executable, "-c", script],
            check=True,
            cwd=Path(__file__).resolve().parents[1],
            capture_output=True,
            text=True,
        )

    def test_ocr_reports_missing_extra(self):
        original_import = builtins.__import__

        def block_ocr_dependencies(name, *args, **kwargs):
            if name.split(".")[0] in {"PIL", "pytesseract"}:
                raise ModuleNotFoundError(name)
            return original_import(name, *args, **kwargs)

        with patch("builtins.__import__", side_effect=block_ocr_dependencies):
            with self.assertRaisesRegex(ImportError, r"\[ocr\]"):
                ocr_text_reaction("unused.png")

    def test_graph_reports_missing_extra(self):
        original_import = builtins.__import__

        def block_graph_dependencies(name, *args, **kwargs):
            if name.split(".")[0] in {"matplotlib", "networkx"}:
                raise ModuleNotFoundError(name)
            return original_import(name, *args, **kwargs)

        with patch("builtins.__import__", side_effect=block_graph_dependencies):
            with self.assertRaisesRegex(ImportError, r"\[graph\]"):
                render_graph({"terms": []})


if __name__ == "__main__":
    unittest.main()
