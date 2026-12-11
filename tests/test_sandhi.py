import unittest
from sanskrit_grammar.sandhi import sandhi_handler, apply_vowel_sandhi, apply_consonant_sandhi

class TestSandhi(unittest.TestCase):
    def test_vowel_sandhi(self):
        # Test vowel sandhi combinations
        self.assertEqual(apply_vowel_sandhi('राम', 'इति'), 'रामेति')
        self.assertEqual(apply_vowel_sandhi('का', 'इति'), 'केति')
        self.assertEqual(apply_vowel_sandhi('देव', 'आलय'), 'देवालय')
        
    def test_consonant_sandhi(self):
        # Test consonant sandhi combinations
        self.assertEqual(apply_consonant_sandhi('वाक्', 'देवी'), 'वाग्देवी')
        self.assertEqual(apply_consonant_sandhi('तत्', 'कार'), 'तत्कार')

    def test_sandhi_handler(self):
        # Test the main sandhi handler function
        self.assertEqual(sandhi_handler('राम', 'इति'), 'रामेति')
        self.assertEqual(sandhi_handler('देव', 'आलय'), 'देवालय')

    def test_invalid_inputs(self):
        # Empty operands are rejected consistently by all public handlers.
        with self.assertRaises(ValueError):
            sandhi_handler('', 'word')
        with self.assertRaises(ValueError):
            sandhi_handler('word', '')
        with self.assertRaises(ValueError):
            apply_vowel_sandhi('', 'अ')
        with self.assertRaises(ValueError):
            apply_consonant_sandhi('अ', '')

if __name__ == '__main__':
    unittest.main()
