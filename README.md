
This Python module provides functions to handle and manipulate various aspects of Sanskrit grammar, including **word generation**, **prefixes (Upasarga)**, **suffixes (Pratyaya)**, **verb conjugation**, **noun declension**, **Sandhi** (joining words), **Sandhi Vechheda** (splitting words), and **tense identification**. The module is designed to be a foundational tool for working with Sanskrit words and sentences in Python, supporting multiple grammatical operations, and it can be extended further as per specific needs.

---

### Key Functions:

1. **Upasarga (Prefix) and Pratyaya (Suffix) Functions**:
   - These functions allow the application of **Upasargas** (prefixes) and **Pratyayas** (suffixes) to a root word. 
   - The module contains predefined lists of common prefixes and suffixes used in Sanskrit grammar, which can be added to root words to generate valid forms.

2. **Sandhi (Joining Words)**:
   - The **sandhi** function applies the rules of Sandhi, which deal with the joining of words in Sanskrit.
   - It simplifies joining two words based on common Sandhi rules (e.g., dropping the last vowel of the first word if it's a vowel and appending the second word).

3. **Sandhi Vechheda (Splitting Words)**:
   - The **sandhi_vechheda** function splits joined words based on common Sandhi rules and returns their components.
   
4. **Verb Conjugation**:
   - A metadata-driven conjugator generates full person/number tables across the ten traditional lakāras for a dhātu's configured pada (Parasmaipada or Ātmanepada).
   - Built-in dhātu metadata can be used directly, and `DhatuSpec` supports gana, pada, it-status, stem overrides, and explicit irregular forms.
   - Results are rule-based approximations; irregular roots and forms may need root-specific metadata.

5. **Noun Declension**:
   - The **declense_noun** function provides simplified declension for a noun based on the **nominative case** and **singular/plural** forms.
   - It can be expanded to handle more cases (genitive, accusative, etc.) and genders (masculine, feminine, neuter).

6. **Tense Identification**:
   - The **identify_tense** function helps identify the tense of a verb based on common suffixes associated with different tenses.
   - It currently recognizes verbs in the present and past tenses.

7. **Word Generation**:
   - The **generate_sanskrit_word** function demonstrates how to generate a valid Sanskrit word by applying both a prefix (Upasarga) and suffix (Pratyaya) to a given root word.

---

### Example Usage:

The following are a few examples demonstrating how to use the module:

```python
import sanskrit_grammar

# Apply Upasarga (prefix) to a root word
print(sanskrit_grammar.apply_upasarga("धार", "प्र"))  
# Output: प्रधार

# Apply Pratyaya (suffix) to a root word
print(sanskrit_grammar.apply_pratyaya("धार", "-त्र"))
# Output: धारत्र

# Generate a word by applying Upasarga and Pratyaya to a root word
print(sanskrit_grammar.generate_sanskrit_word("धार", "प्र", "-त्र"))
# Output: प्रधारत्र
```

### Lakāra conjugation

Use the dedicated `sanskrit_lakar` API to generate one form, a complete
3-person × 3-number table, or all ten lakāra tables:

```python
from sanskrit_grammar.sanskrit_lakar import (
    Lakara,
    Purusha,
    Vacana,
    conjugate,
    conjugate_all_lakaras,
    get_dhatu,
)

bhu = get_dhatu("भू")

print(conjugate(bhu, Lakara.LAT, Purusha.PRATHAMA, Vacana.EKAVACHANA))
# भवति

all_forms = conjugate_all_lakaras(bhu)
present_table = all_forms[Lakara.LAT]
print(present_table[Purusha.PRATHAMA][Vacana.BAHUVACHANA])
# भवन्ति
```

The ten available enum members are `LAT` (लट्), `LIT` (लिट्), `LUT` (लुट्),
`LRIT` (लृट्), `LOT` (लोट्), `LANG` (लङ्), `VIDHILING` (विधिलिङ्), `LUNG`
(लुङ्), `LRING` (लृङ्), and `ASHIRLING` (आशीर्लिङ्). `ALL_LAKARAS` lists the
complete set; `SCHOOL_LAKARAS` lists the five commonly taught lakāras.

For a new regular root, provide its gana and pada. Irregular or class-specific
roots can supply stem overrides or exact forms with `DhatuSpec`:

```python
from sanskrit_grammar.sanskrit_lakar import (
    Gana,
    ItStatus,
    Lakara,
    Pada,
    Purusha,
    Vacana,
    conjugate,
    make_dhatu,
)

path_root = make_dhatu(
    "पठ्",
    gana=Gana.BHVADI,
    pada=Pada.PARASMAIPADA,
    it_status=ItStatus.ANIT,
)
print(conjugate(path_root, Lakara.LAT, Purusha.PRATHAMA, Vacana.EKAVACHANA))
# पठति
```

For compatibility, the top-level `conjugate_verb`, `conjugate_verb_all_lakaras`,
and `generate_sanskrit_word` functions also accept a `DhatuSpec` through their
`profile=` parameter. See the [lakāra API documentation](docs/source/modules/sanskrit_lakar.rst)
for the metadata fields and details.

### Śabdarūpa declension

The separate `shabd_roop` engine generates the eight-case, three-number
paradigms for masculine a-stems, feminine ā-stems, and neuter a-stems:

```python
from sanskrit_grammar.shabd_roop import Linga, generate_shabd_roop

forms = generate_shabd_roop("बालक", Linga.PULLINGA)
print(forms["प्रथमा"]["एकवचन"])
# बालकः
print(forms["सम्बोधन"]["एकवचन"])
# हे बालक!
```

Use the stem with its normal spelling: masculine/neuter a-stems such as
`बालक` and `फल` have no written final vowel, while feminine ā-stems such as
`लता` end in `ा`. The engine also applies ṇatva to forms such as रामेण and
रामाणाम् when the stem triggers that rule. These are the initial supported
patterns; other stem classes and irregular paradigms are not yet included.

### Morphological analysis

The analyzer uses a small built-in sample of roots, prefixes, and suffixes.
`analyze_sanskrit_word()` returns a dictionary with Sanskrit keys for valid
Devanagari input, and `{}` for empty or non-Devanagari input:

```python
from sanskrit_grammar.morphological_analyzer import (
    analyze_sanskrit_word,
    identify_pratyaya,
)

print(analyze_sanskrit_word("प्रगच्छति"))
# {'शब्द': 'प्रगच्छति', 'धातु': 'गम्', 'प्रत्यय': 'ति',
#  'उपसर्ग': 'प्र', 'अतिरिक्त_प्रत्यय': None}

print(identify_pratyaya("करोति"))
# ति
```

`identify_pratyaya()` returns the matching suffix as a string, or `None` when
no known suffix is found.

---

### Features:
- **Modularity**: Each function in the module is independent, allowing users to pick and use only the functions they need.
- **Extendability**: The module is designed to be extended. You can add more complex conjugation rules, declension types, or Sandhi handling as necessary.
- **Sanskrit Grammar Rules**: Includes a simplified version of the complex rules for **Sandhi**, **verb conjugation**, and **noun declension**.

---

### Use Cases:
- **Sanskrit NLP Projects**: This module can be used in projects that involve processing Sanskrit text, such as building an NLP pipeline or generating words using grammatical rules.
- **Learning Aid**: A useful tool for Sanskrit learners to understand and generate conjugated verbs, declined nouns, and apply grammatical rules to words.
- **Sanskrit-based Applications**: It can serve as a backend for Sanskrit-related applications like text processing, grammar checking, and automated word generation.

---

### Potential Improvements:
- **Expanded Dhātu Coverage**: Add and validate more root-specific metadata, especially for irregular and less-common forms.
- **Complete Declension**: Implement full noun declension for all cases and genders.
- **Advanced Sandhi**: Improve Sandhi and Sandhi Vechheda to handle more complex forms, including exceptions and advanced rules.
- **Integrating with NLP tools**: The module can be integrated with other NLP libraries for tokenization, morphological analysis, etc.

---

This module provides a solid foundation for working with Sanskrit grammar, allowing users to perform various grammatical operations programmatically. It is ideal for anyone working with Sanskrit text or developing applications that require grammatical analysis and word generation.
