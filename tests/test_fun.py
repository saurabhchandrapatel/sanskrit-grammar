import unittest

from sanskrit_grammar.ashtadhyayi_simulator import PaniniSutras
from sanskrit_grammar.morphology import generate_noun_forms, generate_verb_forms
from sanskrit_grammar.samasa import form_samasa
from sanskrit_grammar.sandhi import sandhi_handler
from sanskrit_grammar.upasarga_pratyaya import add_pratyaya, add_upasarga


class TestGrammarWorkflows(unittest.TestCase):
    def test_noun_declension_workflow(self):
        forms = generate_noun_forms("राम", "m")
        self.assertEqual(forms["प्रथमा"]["एकवचन"], "रामः")

    def test_verb_conjugation_workflow(self):
        forms = generate_verb_forms("भू", "p", "lat")
        self.assertEqual(forms["प्रथम"], {
            "एकवचन": "भवति",
            "द्विवचन": "भवतः",
            "बहुवचन": "भवन्ति"
        })

    def test_sutra_application_workflow(self):
        sutras = PaniniSutras()
        self.assertEqual(sutras.apply_sutra("nakara_svara", "राजन"), "राजं")
        self.assertEqual(sutras.apply_sutra("vowel_to_vowel_rule", "माला"), "माली")

    def test_sandhi_workflow(self):
        self.assertEqual(sandhi_handler("राम", "इति"), "रामेति")

    def test_compound_formation_workflow(self):
        self.assertEqual(form_samasa("नील", "उत्पल", "karmadharaya"), "नीलोत्पल")

    def test_prefix_and_suffix_workflow(self):
        self.assertEqual(add_upasarga("गम्", "प्र"), "प्रगम्")
        self.assertEqual(add_pratyaya("गम्", "त"), "गमत")


if __name__ == "__main__":
    unittest.main()
