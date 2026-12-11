import unittest
from sanskrit_grammar.morphological_analyzer import analyze_sanskrit_word, identify_pratyaya

class TestMorphologicalAnalyzer(unittest.TestCase):
    def test_analyze_sanskrit_word(self):
        result = analyze_sanskrit_word('गच्छति')
        self.assertEqual(result, {
            'शब्द': 'गच्छति',
            'धातु': 'गम्',
            'प्रत्यय': 'ति',
            'उपसर्ग': None,
            'अतिरिक्त_प्रत्यय': None
        })
        
    def test_identify_pratyaya(self):
        self.assertEqual(identify_pratyaya('करोति'), 'ति')
        
    def test_with_upasarga(self):
        result = analyze_sanskrit_word('प्रगच्छति')
        self.assertEqual(result['उपसर्ग'], 'प्र')
        self.assertEqual(result['शब्द'], 'प्रगच्छति')

    def test_invalid_input(self):
        self.assertEqual(analyze_sanskrit_word(''), {})
        self.assertEqual(analyze_sanskrit_word('   '), {})
        self.assertEqual(analyze_sanskrit_word('xyz123'), {})
        self.assertEqual(analyze_sanskrit_word('रामabc'), {})
        self.assertIsNone(identify_pratyaya('xyz123'))

if __name__ == '__main__':
    unittest.main()
