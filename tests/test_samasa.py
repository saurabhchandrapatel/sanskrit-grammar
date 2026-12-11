import unittest

from sanskrit_grammar.samasa import form_samasa, split_samasa


class TestSamasa(unittest.TestCase):
    def test_avyayibhava(self):
        self.assertEqual(form_samasa("यथा", "शक्ति", "avyayibhava"), "यथाशक्ति")
        self.assertIsNone(form_samasa("सम्", "अर्थ", "avyayibhava"))

    def test_tatpurusa(self):
        self.assertEqual(form_samasa("धर्म", "ज्ञ", "tatpurusa"), "धर्मज्ञ")

    def test_karmadharaya(self):
        self.assertEqual(form_samasa("नील", "उत्पल", "karmadharaya"), "नीलोत्पल")

    def test_dvigu(self):
        self.assertEqual(form_samasa("त्रि", "लोक", "dvigu"), "त्रिलोक")
        self.assertIsNone(form_samasa("शत", "पथ", "dvigu"))

    def test_dvandva(self):
        self.assertEqual(form_samasa("राम", "लक्ष्मण", "dvandva"), "रामलक्ष्मण")

    def test_bahuvrihi(self):
        self.assertEqual(form_samasa("पीत", "अम्बर", "bahuvrihi"), "पीताम्बर")

    def test_invalid_type_raises(self):
        with self.assertRaises(ValueError):
            form_samasa("राम", "लक्ष्मण", "unknown")

    def test_compound_splitting_is_explicitly_unavailable(self):
        with self.assertRaisesRegex(NotImplementedError, "dictionary-backed"):
            split_samasa("नीलोत्पल")


if __name__ == "__main__":
    unittest.main()
