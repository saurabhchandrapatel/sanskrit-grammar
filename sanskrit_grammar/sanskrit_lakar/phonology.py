"""Devanagari phonology, Sandhi, Guna/Vriddhi, Augment, and Reduplication rules."""

from __future__ import annotations

from typing import List, Tuple

VIRAMA = "्"
VISARGA = "ः"
ANUSVARA = "ं"

# Independent vowels -> dependent matra (None means inherent 'अ')
VOWEL_TO_MATRA = {
    "अ": "",
    "आ": "ा",
    "इ": "ि",
    "ई": "ी",
    "उ": "ु",
    "ऊ": "ू",
    "ऋ": "ृ",
    "ॠ": "ॄ",
    "ऌ": "ॢ",
    "ए": "े",
    "ऐ": "ै",
    "ओ": "ो",
    "औ": "ौ",
}

MATRA_TO_VOWEL = {m: v for v, m in VOWEL_TO_MATRA.items() if m}
INDEPENDENT_VOWELS = set(VOWEL_TO_MATRA.keys())
ALL_MATRAS = set(MATRA_TO_VOWEL.keys())

CONSONANTS = set(
    "कखगघङचछजझञटठडढणतथदधनपफबभमयरलवशषसहळ"
)

# Guna and Vriddhi maps (Panini 1.1.1 - 1.1.3)
GUNA_MAP = {
    "अ": "अ",
    "आ": "आ",
    "इ": "ए",
    "ई": "ए",
    "उ": "ओ",
    "ऊ": "ओ",
    "ऋ": "अर्",
    "ॠ": "अर्",
    "ऌ": "अल्",
    "ए": "ए",
    "ओ": "ओ",
}

VRIDDHI_MAP = {
    "अ": "आ",
    "आ": "आ",
    "इ": "ऐ",
    "ई": "ऐ",
    "उ": "औ",
    "ऊ": "औ",
    "ऋ": "आर्",
    "ॠ": "आर्",
    "ऌ": "आल्",
    "ए": "ऐ",
    "ऐ": "ऐ",
    "ओ": "औ",
    "औ": "औ",
}

# Vowel Sandhi with preceding 'अ' (stem-final 'अ' + suffix-initial vowel)
A_PLUS_VOWEL = {
    "अ": "अ",     # पररूप (अतो गुणे)
    "आ": "आ",
    "इ": "ए",     # गुण
    "ई": "ए",
    "उ": "ओ",     # गुण
    "ऊ": "ओ",
    "ए": "ए",     # पररूप in tinanta / Atmanepada
    "ऐ": "ऐ",     # वृद्धि
    "ओ": "ओ",
    "औ": "औ",
}

# Vowels/consonants triggering स -> ष (इण्कोः - Panini 8.3.59)
SHATVA_TRIGGERS = {"इ", "ई", "उ", "ऊ", "ऋ", "ॠ", "ए", "ऐ", "ओ", "औ", "क", "र"}

# Retroflex / palatal / dental stops & sibilants that block णत्व (न -> ण)
NATVA_BLOCKERS = set("चछजझञटठडढणतथदधनलशस")
NATVA_TRIGGERS = {"ऋ", "ॠ", "र", "ष"}

# Reduplication (अभ्यास) consonant simplification map
ABHYASA_CONSONANT_MAP = {
    "क": "क", "ख": "क", "ग": "ग", "घ": "ग",
    "च": "च", "छ": "च", "ज": "ज", "झ": "ज",
    "ट": "ट", "ठ": "ट", "ड": "ड", "ढ": "ड",
    "त": "त", "थ": "त", "द": "द", "ध": "द",
    "प": "प", "फ": "प", "ब": "ब", "भ": "ब",
    "क": "च",  # कुहोश्चुः (velars -> palatals in abhyasa)
    "ख": "च",
    "ग": "ज",
    "घ": "ज",
    "ह": "ज",
}
# Fix velar->palatal overrides cleanly
ABHYASA_CONSONANT_MAP.update({
    "क": "च", "ख": "च", "ग": "ज", "घ": "ज", "ह": "ज",
    "श": "श", "ष": "स", "स": "स", "य": "य", "र": "र", "ल": "ल", "व": "व",
    "न": "न", "म": "म", "ङ": "ङ", "ञ": "ञ", "ण": "ण",
})


def decompose(word: str) -> List[str]:
    """Split Devanagari string into phoneme tokens (consonants + vowels).

    Example:
        'पठ्' -> ['प', 'अ', 'ठ']
        'पठति' -> ['प', 'अ', 'ठ', 'अ', 'त', 'इ']
        'क्रीड्' -> ['क', 'र', 'ई', 'ड']
    """
    tokens: List[str] = []
    i = 0
    n = len(word)
    while i < n:
        ch = word[i]
        if ch in CONSONANTS:
            tokens.append(ch)
            if i + 1 < n and word[i + 1] == VIRAMA:
                i += 2
            elif i + 1 < n and word[i + 1] in ALL_MATRAS:
                tokens.append(MATRA_TO_VOWEL[word[i + 1]])
                i += 2
            else:
                tokens.append("अ")
                i += 1
        elif ch in INDEPENDENT_VOWELS:
            tokens.append(ch)
            i += 1
        elif ch in (ANUSVARA, VISARGA):
            tokens.append(ch)
            i += 1
        else:
            tokens.append(ch)
            i += 1
    return tokens


def compose(tokens: List[str]) -> str:
    """Recombine phoneme tokens into valid Devanagari text."""
    out: List[str] = []
    i = 0
    n = len(tokens)
    while i < n:
        tok = tokens[i]
        if tok in CONSONANTS:
            if i + 1 < n and tokens[i + 1] in INDEPENDENT_VOWELS:
                vowel = tokens[i + 1]
                out.append(tok + VOWEL_TO_MATRA[vowel])
                i += 2
            else:
                out.append(tok + VIRAMA)
                i += 1
        else:
            out.append(tok)
            i += 1
    return "".join(out)


def ends_with_inherent_a(stem: str) -> bool:
    """Return True if the Devanagari stem ends in vowel 'अ'."""
    toks = decompose(stem)
    return bool(toks) and toks[-1] == "अ"


def attach_suffix_to_a_stem(stem: str, suffix: str) -> str:
    """Join an अ-ending stem with a Sanskrit suffix cleanly.

    Handles:
    - Vowel-initial suffixes via A_PLUS_VOWEL sandhi (अ+इ->ए, अ+ए->ए, अ+आ->आ)
    - Consonant-initial suffixes directly
    - Nasalization / drop of final 'अ' before 'न्ते'/'न्ति'/'न्तु'/'न्त'
    """
    stem_toks = decompose(stem)
    suf_toks = decompose(suffix)
    if not stem_toks:
        return suffix
    if not suf_toks:
        return stem

    if stem_toks[-1] == "अ" and suf_toks[0] in INDEPENDENT_VOWELS:
        merged_vowel = A_PLUS_VOWEL.get(suf_toks[0], suf_toks[0])
        return compose(stem_toks[:-1] + [merged_vowel] + suf_toks[1:])

    return compose(stem_toks + suf_toks)


def attach_suffix(stem: str, suffix: str) -> str:
    """General Devanagari stem + suffix joiner (handles halanta + vowel cleanly)."""
    stem_toks = decompose(stem)
    suf_toks = decompose(suffix)
    if not stem_toks:
        return suffix
    if not suf_toks:
        return stem

    # If stem ends in 'अ' and suffix starts with a vowel -> apply A_PLUS_VOWEL
    if stem_toks[-1] == "अ" and suf_toks[0] in INDEPENDENT_VOWELS:
        merged = A_PLUS_VOWEL.get(suf_toks[0], suf_toks[0])
        return compose(stem_toks[:-1] + [merged] + suf_toks[1:])

    # If stem ends in consonant (halanta) and suffix starts with vowel -> compose merges them!
    return compose(stem_toks + suf_toks)


def apply_at_augment(stem: str) -> str:
    """Apply past-tense augment अट् / आट् (अ- or आ+vowel -> वृद्धिरार्धधातुक)."""
    toks = decompose(stem)
    if not toks:
        return stem
    if toks[0] in INDEPENDENT_VOWELS:
        vriddhi_vowel = VRIDDHI_MAP.get(toks[0], toks[0])
        if vriddhi_vowel in ("आर्", "आल्"):
            return compose(["आ", vriddhi_vowel[1]] + toks[1:])
        return compose([vriddhi_vowel] + toks[1:])
    return compose(["अ"] + toks)


def apply_guna_to_root(root: str) -> str:
    """Apply Guṇa to the penultimate (लघूपध) or final vowel of a dhātu."""
    toks = decompose(root)
    if not toks:
        return root

    # Find last vowel index
    vowel_indices = [idx for idx, t in enumerate(toks) if t in INDEPENDENT_VOWELS]
    if not vowel_indices:
        return root

    v_idx = vowel_indices[-1]
    v = toks[v_idx]
    trailing_consonants = len(toks) - 1 - v_idx

    # Heavy syllable check (गुरु / संयोगे): long vowel or followed by conjunct (>1 consonant) blocks laghupadha guna
    if trailing_consonants >= 2:
        return root
    if trailing_consonants == 1 and v in ("आ", "ई", "ऊ", "ए", "ऐ", "ओ", "औ"):
        return root

    guna = GUNA_MAP.get(v, v)
    if guna == v:
        return root

    # Replace vowel with guna (handling अर् / अल्)
    guna_toks = list(guna) if guna in ("अर्", "अल्") else [guna]
    # Note: 'अर्' in decompose representation is ['अ', 'र']
    if guna == "अर्":
        guna_toks = ["अ", "र"]
    elif guna == "अल्":
        guna_toks = ["अ", "ल"]

    new_toks = toks[:v_idx] + guna_toks + toks[v_idx + 1:]

    # Final vowel Guna before 'अ' (e.g., भो + अ -> भव, ने + अ -> नय)
    return compose(new_toks)


def apply_sandhi_before_a(base: str) -> str:
    """Apply Ayādi sandhi when a base ending in ए/ओ/ऐ/औ precedes 'अ'."""
    toks = decompose(base)
    if not toks:
        return base
    last = toks[-1]
    ayadi = {
        "ए": ["अ", "य", "अ"],
        "ओ": ["अ", "व", "अ"],
        "ऐ": ["आ", "य", "अ"],
        "औ": ["आ", "व", "अ"],
    }
    if last in ayadi:
        return compose(toks[:-1] + ayadi[last])
    if last in INDEPENDENT_VOWELS:
        return compose(toks + ["अ"])
    return compose(toks + ["अ"])


def apply_shatva_to_sya(base: str) -> str:
    """Convert स्य -> ष्य when preceded by इ/उ/ऋ/ए/ओ/क/र् (Panini 8.3.59)."""
    toks = decompose(base)
    if not toks:
        return base + "स्य"
    last = toks[-1]
    if last in SHATVA_TRIGGERS:
        return compose(toks + ["ष", "य", "अ"])
    return compose(toks + ["स", "य", "अ"])


def apply_natva(word: str) -> str:
    """Convert न -> ण in suffix position when triggered by ऋ/र/ष without blockers."""
    toks = decompose(word)
    # Only check the last occurrence of 'न' (suffix -आनि)
    if len(toks) >= 2 and toks[-2] == "न" and toks[-1] == "इ":
        prefix = toks[:-2]
        last_trig = -1
        for i, t in enumerate(prefix):
            if t in NATVA_TRIGGERS:
                last_trig = i
        if last_trig != -1:
            between = prefix[last_trig + 1:]
            if not any(t in NATVA_BLOCKERS for t in between):
                return compose(prefix + ["ण", "इ"])
    return word


def reduplicate_root(root: str) -> str:
    """Generate a basic Panini Abhyāsa (reduplication) syllable for Liṭ."""
    toks = decompose(root)
    if not toks:
        return root

    first_cons = None
    first_vowel = "अ"
    for t in toks:
        if t in CONSONANTS and first_cons is None:
            first_cons = ABHYASA_CONSONANT_MAP.get(t, t)
        elif t in INDEPENDENT_VOWELS:
            # Shorten abhyasa vowel: इ/ई/ए -> इ, उ/ऊ/ओ -> उ, ऋ/आ -> अ
            if t in ("इ", "ई", "ए", "ऐ"):
                first_vowel = "इ"
            elif t in ("उ", "ऊ", "ओ", "औ"):
                first_vowel = "उ"
            else:
                first_vowel = "अ"
            break

    abhyasa = [first_cons, first_vowel] if first_cons else [first_vowel]
    return compose(abhyasa + toks)
