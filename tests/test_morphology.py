import unittest

from sanskrit_grammar.morphology import generate_noun_forms, generate_verb_forms


class TestMorphology(unittest.TestCase):
    def test_masculine_noun_declension(self):
        forms = generate_noun_forms("राम", "m")
        self.assertEqual(forms["प्रथमा"], {
            "एकवचन": "रामः",
            "द्विवचन": "रामौ",
            "बहुवचन": "रामाः"
        })
        self.assertEqual(forms["द्वितीया"]["एकवचन"], "रामम्")

    def test_feminine_noun_declension(self):
        forms = generate_noun_forms("लत", "f")
        self.assertEqual(forms["प्रथमा"], {
            "एकवचन": "लता",
            "द्विवचन": "लते",
            "बहुवचन": "लताः"
        })

    def test_neuter_noun_declension(self):
        forms = generate_noun_forms("ज्ञान", "n")
        self.assertEqual(forms["प्रथमा"], {
            "एकवचन": "ज्ञानम्",
            "द्विवचन": "ज्ञाने",
            "बहुवचन": "ज्ञानानि"
        })
        self.assertEqual(forms["द्वितीया"], forms["प्रथमा"])

    def test_parasmaipada_present_conjugation(self):
        forms = generate_verb_forms("भू", "p", "lat")
        self.assertEqual(forms["प्रथम"], {
            "एकवचन": "भवति",
            "द्विवचन": "भवतः",
            "बहुवचन": "भवन्ति"
        })

    def test_atmanepada_present_conjugation(self):
        forms = generate_verb_forms("सेव", "a", "lat")
        self.assertEqual(forms["प्रथम"], {
            "एकवचन": "सेवते",
            "द्विवचन": "सेवेते",
            "बहुवचन": "सेवन्ते"
        })

    def test_parasmaipada_imperative(self):
        forms = generate_verb_forms("नी", "p", "lot")
        self.assertEqual(forms["प्रथम"]["एकवचन"], "नयतु")
        self.assertEqual(forms["मध्यम"]["एकवचन"], "नयहि")


if __name__ == "__main__":
    unittest.main()
