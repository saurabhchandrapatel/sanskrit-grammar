"""Declension tables for common Sanskrit a- and ā-stem nouns."""

from __future__ import annotations

from enum import Enum
from typing import Dict, Mapping, Tuple


class Linga(str, Enum):
    """Gender of a nominal stem."""

    PULLINGA = "पुल्लिङ्ग"
    STRILINGA = "स्त्रीलिङ्ग"
    NAPUMSAKALINGA = "नपुंसकलिङ्ग"


VIBHAKTIS: Tuple[str, ...] = (
    "प्रथमा",
    "द्वितीया",
    "तृतीया",
    "चतुर्थी",
    "पञ्चमी",
    "षष्ठी",
    "सप्तमी",
    "सम्बोधन",
)
VACANAS: Tuple[str, ...] = ("एकवचन", "द्विवचन", "बहुवचन")

_A_STEM_MASCULINE: Mapping[str, Tuple[str, str, str]] = {
    "प्रथमा": ("ः", "ौ", "ाः"),
    "द्वितीया": ("म्", "ौ", "ान्"),
    "तृतीया": ("ेन", "ाभ्याम्", "ैः"),
    "चतुर्थी": ("ाय", "ाभ्याम्", "ेभ्यः"),
    "पञ्चमी": ("ात्", "ाभ्याम्", "ेभ्यः"),
    "षष्ठी": ("स्य", "योः", "ानाम्"),
    "सप्तमी": ("े", "योः", "ेषु"),
    "सम्बोधन": ("", "ौ", "ाः"),
}

_A_STEM_NEUTER: Mapping[str, Tuple[str, str, str]] = {
    **_A_STEM_MASCULINE,
    "प्रथमा": ("म्", "े", "ानि"),
    "द्वितीया": ("म्", "े", "ानि"),
    "सम्बोधन": ("", "े", "ानि"),
}

_AA_STEM_FEMININE: Mapping[str, Tuple[str, str, str]] = {
    "प्रथमा": ("ा", "े", "ाः"),
    "द्वितीया": ("ाम्", "े", "ाः"),
    "तृतीया": ("या", "ाभ्याम्", "ाभिः"),
    "चतुर्थी": ("ायै", "ाभ्याम्", "ाभ्यः"),
    "पञ्चमी": ("ायाः", "ाभ्याम्", "ाभ्यः"),
    "षष्ठी": ("ायाः", "योः", "ानाम्"),
    "सप्तमी": ("ायाम्", "योः", "ासु"),
    "सम्बोधन": ("े", "े", "ाः"),
}

_ENDING_TABLES: Mapping[Linga, Mapping[str, Tuple[str, str, str]]] = {
    Linga.PULLINGA: _A_STEM_MASCULINE,
    Linga.STRILINGA: _AA_STEM_FEMININE,
    Linga.NAPUMSAKALINGA: _A_STEM_NEUTER,
}

_LINGA_ALIASES = {
    "m": Linga.PULLINGA,
    "masculine": Linga.PULLINGA,
    "पुरुष": Linga.PULLINGA,
    "पुंलिङ्ग": Linga.PULLINGA,
    "पुल्लिङ्ग": Linga.PULLINGA,
    "f": Linga.STRILINGA,
    "feminine": Linga.STRILINGA,
    "स्त्री": Linga.STRILINGA,
    "स्त्रीलिङ्ग": Linga.STRILINGA,
    "n": Linga.NAPUMSAKALINGA,
    "neuter": Linga.NAPUMSAKALINGA,
    "नपुंसक": Linga.NAPUMSAKALINGA,
    "नपुंसकलिङ्ग": Linga.NAPUMSAKALINGA,
}

_DEVANAGARI_CONSONANTS = set("कखगघङचछजझञटठडढणतथदधनपफबभमयरलवशषसहळ")
_NATVA_TRIGGERS = set("ऋॠरष")
_NATVA_BLOCKERS = set("चछजझञटठडढणतथदधनलशस")
_NATVA_ENDINGS = {"ेन": "ेण", "ानाम्": "ाणाम्"}


def _normalize_linga(linga: str | Linga) -> Linga:
    """Resolve a gender enum or accepted string alias to its canonical value."""
    if isinstance(linga, Linga):
        return linga
    if isinstance(linga, str):
        normalized = linga.strip().lower()
        if normalized in _LINGA_ALIASES:
            return _LINGA_ALIASES[normalized]
    raise ValueError("linga must be masculine, feminine, or neuter")


def _get_stem(pratipadika: str, linga: Linga) -> str:
    """Validate a supported stem shape and remove ā from feminine ā-stems."""
    if not isinstance(pratipadika, str):
        raise TypeError("pratipadika must be a string")
    word = pratipadika.strip()
    if not word:
        raise ValueError("pratipadika must not be empty")

    if linga == Linga.STRILINGA:
        if not word.endswith("ा"):
            raise ValueError("feminine ā-stem must end with ा")
        return word[:-1]

    if word[-1] not in _DEVANAGARI_CONSONANTS:
        raise ValueError("masculine and neuter a-stems must end in a Devanagari consonant")
    return word


def _apply_natva(stem: str, ending: str) -> str:
    """Retroflex an ending's न when the stem triggers ṇatva without blockers."""
    transformed_ending = _NATVA_ENDINGS.get(ending)
    if transformed_ending is None:
        return ending

    triggers = [index for index, character in enumerate(stem) if character in _NATVA_TRIGGERS]
    if not triggers:
        return ending

    last_trigger = triggers[-1]
    intervening = stem[last_trigger + 1:]
    if any(character in _NATVA_BLOCKERS for character in intervening):
        return ending
    return transformed_ending


def generate_shabd_roop(
    pratipadika: str,
    linga: str | Linga,
) -> Dict[str, Dict[str, str]]:
    """Generate all eight cases and three numbers for a supported nominal stem.

    Supported patterns are masculine a-stems, feminine ā-stems, and neuter
    a-stems. Masculine/neuter stems are supplied without a final virama (for
    example ``बालक``); feminine stems are supplied with their final ``ा``
    (for example ``लता``). Vocative forms include ``हे`` and an exclamation
    mark, matching the conventional learner-facing table style.
    """
    gender = _normalize_linga(linga)
    stem = _get_stem(pratipadika, gender)
    endings = _ENDING_TABLES[gender]
    forms: Dict[str, Dict[str, str]] = {}

    for vibhakti in VIBHAKTIS:
        forms[vibhakti] = {}
        for index, vacana in enumerate(VACANAS):
            ending = endings[vibhakti][index]
            if vibhakti == "सम्बोधन":
                form = "हे {}{}!".format(stem, ending)
            else:
                form = stem + _apply_natva(stem, ending)
            forms[vibhakti][vacana] = form

    return forms


__all__ = ["Linga", "VACANAS", "VIBHAKTIS", "generate_shabd_roop"]
