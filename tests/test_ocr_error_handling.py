import sys
import types
import unittest
from unittest.mock import MagicMock, patch

from sanskrit_grammar import ocr_text_reaction


class TestOcrErrorHandling(unittest.TestCase):
    def setUp(self):
        self.pytesseract = types.ModuleType("pytesseract")

        class TesseractNotFoundError(OSError):
            pass

        class TesseractError(RuntimeError):
            pass

        self.pytesseract.TesseractNotFoundError = TesseractNotFoundError
        self.pytesseract.TesseractError = TesseractError
        self.pytesseract.image_to_string = MagicMock()

        self.pil = types.ModuleType("PIL")
        self.image_module = types.ModuleType("PIL.Image")
        self.image_module.open = MagicMock()
        self.pil.Image = self.image_module
        self.modules = patch.dict(
            sys.modules,
            {"pytesseract": self.pytesseract, "PIL": self.pil},
        )
        self.modules.start()
        self.addCleanup(self.modules.stop)

    def test_image_read_error_is_logged_and_reraised(self):
        error = FileNotFoundError("image not found")
        self.image_module.open.side_effect = error

        with self.assertLogs("sanskrit_grammar", level="ERROR") as captured:
            with self.assertRaises(FileNotFoundError) as raised:
                ocr_text_reaction("missing.png")

        self.assertIs(raised.exception, error)
        self.assertIn("missing.png", captured.output[0])

    def test_tesseract_error_is_logged_and_reraised(self):
        self.image_module.open.return_value.__enter__.return_value = object()
        error = self.pytesseract.TesseractNotFoundError("engine not found")
        self.pytesseract.image_to_string.side_effect = error

        with self.assertLogs("sanskrit_grammar", level="ERROR") as captured:
            with self.assertRaises(self.pytesseract.TesseractNotFoundError) as raised:
                ocr_text_reaction("scan.png")

        self.assertIs(raised.exception, error)
        self.assertIn("Tesseract executable not found", captured.output[0])

    def test_tesseract_processing_error_is_logged_and_reraised(self):
        self.image_module.open.return_value.__enter__.return_value = object()
        error = self.pytesseract.TesseractError("OCR process failed")
        self.pytesseract.image_to_string.side_effect = error

        with self.assertLogs("sanskrit_grammar", level="ERROR") as captured:
            with self.assertRaises(self.pytesseract.TesseractError) as raised:
                ocr_text_reaction("scan.png")

        self.assertIs(raised.exception, error)
        self.assertIn("Tesseract failed", captured.output[0])


if __name__ == "__main__":
    unittest.main()
