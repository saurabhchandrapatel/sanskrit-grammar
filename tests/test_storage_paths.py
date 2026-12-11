import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path


class TestStoragePaths(unittest.TestCase):
    def test_data_directory_environment_variable_configures_paths(self):
        repository_root = Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as temp_dir:
            data_directory = Path(temp_dir) / "app-data"
            environment = os.environ.copy()
            environment["SANSKRIT_GRAMMAR_DATA_DIR"] = str(data_directory)
            environment.pop("SANSKRIT_GRAMMAR_DB_PATH", None)
            environment.pop("SANSKRIT_GRAMMAR_DICTIONARY_PATH", None)
            existing_python_path = environment.get("PYTHONPATH")
            environment["PYTHONPATH"] = str(repository_root)
            if existing_python_path:
                environment["PYTHONPATH"] += os.pathsep + existing_python_path

            result = subprocess.run(
                [
                    sys.executable,
                    "-c",
                    (
                        "from sanskrit_grammar.sanskrit_hindi_accessor import "
                        "DB_NAME, DICTIONARY_FILE; "
                        "print(DB_NAME); print(DICTIONARY_FILE)"
                    ),
                ],
                check=True,
                cwd=temp_dir,
                env=environment,
                capture_output=True,
                text=True,
            )

        paths = [Path(line) for line in result.stdout.splitlines()]
        self.assertEqual(
            paths[0].resolve(),
            (data_directory / "sanskrit_hindi_dict.db").resolve(),
        )
        self.assertEqual(
            paths[1].resolve(),
            (data_directory / "comprehensive_sanskrit_dictionary.json").resolve(),
        )


if __name__ == "__main__":
    unittest.main()
