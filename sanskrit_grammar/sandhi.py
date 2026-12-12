# Sandhi patterns for vowel and consonant combinations
VOWEL_SANDHI = {
    'अ': {'अ': 'आ', 'आ': 'आ', 'इ': 'ए', 'ई': 'ए', 'उ': 'ओ', 'ऊ': 'ओ'},
    'आ': {'अ': 'आ', 'आ': 'आ', 'इ': 'ए', 'ई': 'ए', 'उ': 'ओ', 'ऊ': 'ओ'},
    'इ': {'अ': 'य', 'आ': 'या', 'इ': 'ई', 'ई': 'ई'},
    'ई': {'अ': 'य', 'आ': 'या', 'इ': 'ई', 'ई': 'ई'},
    'उ': {'अ': 'व', 'आ': 'वा', 'उ': 'ऊ', 'ऊ': 'ऊ'},
    'ऊ': {'अ': 'व', 'आ': 'वा', 'उ': 'ऊ', 'ऊ': 'ऊ'},
}

# Sandhi pattern for consonants (simplified)
CONSONANT_SANDHI = {
    'क': {'क': 'क', 'ग': 'ग', 'घ': 'घ'},
    'ग': {'क': 'ग', 'ग': 'ग', 'घ': 'घ'},
    'च': {'च': 'च', 'ज': 'ज', 'झ': 'झ'},
    'ज': {'च': 'ज', 'ज': 'ज', 'झ': 'झ'},
    'ट': {'ट': 'ट', 'ठ': 'ठ', 'ड': 'ड'},
    'ड': {'ट': 'ड', 'ड': 'ड', 'ढ': 'ढ'}
}

VOWEL_SIGNS = {
    'ा': 'आ', 'ि': 'इ', 'ी': 'ई', 'ु': 'उ', 'ू': 'ऊ',
    'ृ': 'ऋ', 'ॄ': 'ॠ', 'ॅ': 'ऍ', 'े': 'ए', 'ै': 'ऐ',
    'ॉ': 'ऑ', 'ो': 'ओ', 'ौ': 'औ'
}

VOWEL_MATRAS = {
    'अ': '', 'आ': 'ा', 'इ': 'ि', 'ई': 'ी', 'उ': 'ु', 'ऊ': 'ू',
    'ऋ': 'ृ', 'ॠ': 'ॄ', 'ए': 'े', 'ऐ': 'ै', 'ओ': 'ो', 'औ': 'ौ'
}

INDEPENDENT_VOWELS = set(VOWEL_MATRAS)
DEVANAGARI_CONSONANT_START = ord('क')
DEVANAGARI_CONSONANT_END = ord('ह')
VIRAMA = '्'


def _validate_words(word1, word2):
    """Ensure both inputs to a sandhi operation are non-empty strings."""
    if not isinstance(word1, str) or not isinstance(word2, str):
        raise TypeError("Sandhi inputs must be strings")
    if not word1 or not word2:
        raise ValueError("Sandhi inputs must not be empty")


def _left_vowel_boundary(word):
    """Return the final vowel and the string without its written vowel."""
    last_char = word[-1]
    if last_char in INDEPENDENT_VOWELS:
        return last_char, word[:-1], True
    if last_char in VOWEL_SIGNS:
        return VOWEL_SIGNS[last_char], word[:-1], False
    if DEVANAGARI_CONSONANT_START <= ord(last_char) <= DEVANAGARI_CONSONANT_END:
        return 'अ', word, False
    return None, word, False


def _combine_vowels(word1, word2, vowel2, result):
    """Join vowel boundaries, using dependent signs after Devanagari consonants."""
    if result.startswith(('य', 'व')):
        glide = result[0]
        vowel = result[1:] or vowel2
        matra = VOWEL_MATRAS.get(vowel)
        if matra is None:
            return word1 + word2
        _, prefix, _ = _left_vowel_boundary(word1)
        return prefix + glide + matra + word2[1:]

    matra = VOWEL_MATRAS.get(result)
    if matra is None:
        return word1 + word2

    _, prefix, independent = _left_vowel_boundary(word1)
    if independent:
        return prefix + result + word2[1:]
    return prefix + matra + word2[1:]


# Function to handle Sandhi based on vowel combinations
def apply_vowel_sandhi(word1, word2):
    """
    Apply common vowel Sandhi rules to independent vowels and Devanagari vowel signs.
    """
    _validate_words(word1, word2)
    vowel1, _, _ = _left_vowel_boundary(word1)
    vowel2 = word2[0]
    if vowel2 not in INDEPENDENT_VOWELS:
        return word1 + word2
    if vowel1 in VOWEL_SANDHI and vowel2 in VOWEL_SANDHI[vowel1]:
        result = VOWEL_SANDHI[vowel1][vowel2]
        return _combine_vowels(word1, word2, vowel2, result)
    return word1 + word2

# Function to handle consonant Sandhi
def apply_consonant_sandhi(word1, word2):
    """
    Apply consonant Sandhi rules for combining two words.
    """
    _validate_words(word1, word2)
    has_virama = word1.endswith(VIRAMA)
    consonant_index = len(word1) - (2 if has_virama else 1)
    final_consonant = word1[consonant_index]
    initial_consonant = word2[0]

    # A final क् is voiced before a following voiced stop: वाक् + देवी -> वाग्देवी.
    voiced_stops = 'गघजझडढदधबभ'
    if has_virama and final_consonant == 'क' and initial_consonant in voiced_stops:
        return word1[:consonant_index] + 'ग्' + word2

    if final_consonant in CONSONANT_SANDHI and initial_consonant in CONSONANT_SANDHI[final_consonant]:
        replacement = CONSONANT_SANDHI[final_consonant][initial_consonant]
        if has_virama:
            return word1[:consonant_index] + replacement + VIRAMA + word2
        return word1[:consonant_index] + replacement + word2[1:]
    return word1 + word2

# Example Sandhi Handling
def sandhi_handler(word1, word2):
    """
    Handle Sandhi for given words.
    """
    _validate_words(word1, word2)
    # Check if the Sandhi is between two vowels or consonants
    vowel1, _, _ = _left_vowel_boundary(word1)
    if vowel1 in VOWEL_SANDHI and word2[0] in INDEPENDENT_VOWELS and word2[0] in VOWEL_SANDHI[vowel1]:
        return apply_vowel_sandhi(word1, word2)
    consonant_index = len(word1) - (2 if word1.endswith(VIRAMA) else 1)
    if word1[consonant_index] in CONSONANT_SANDHI or (
        word1.endswith(VIRAMA) and word1[consonant_index] == 'क'
    ):
        return apply_consonant_sandhi(word1, word2)
    else:
        return word1 + word2
