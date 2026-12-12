"""Core Sanskrit grammar enums and data structures."""

from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum
from typing import Dict, Optional, Tuple


class Lakara(str, Enum):
    """The 10 Sanskrit Lakaras (tenses/moods)."""

    LAT = "लट्"         # Present
    LRIT = "लृट्"       # Simple Future
    LANG = "लङ्"        # Imperfect Past
    LOT = "लोट्"        # Imperative
    VIDHILING = "विधिलिङ्"  # Potential / Optative
    LIT = "लिट्"        # Perfect Past
    LUT = "लुट्"        # Periphrastic Future
    LRING = "लृङ्"      # Conditional
    ASHIRLING = "आशीर्लिङ्"  # Benedictive
    LUNG = "लुङ्"       # Aorist

    @property
    def english_name(self) -> str:
        """Return the English tense or mood label for this lakara."""
        return {
            Lakara.LAT: "Present (Lat)",
            Lakara.LRIT: "Simple Future (Lrit)",
            Lakara.LANG: "Imperfect Past (Lang)",
            Lakara.LOT: "Imperative (Lot)",
            Lakara.VIDHILING: "Potential / Optative (Vidhiling)",
            Lakara.LIT: "Perfect Past (Lit)",
            Lakara.LUT: "Periphrastic Future (Lut)",
            Lakara.LRING: "Conditional (Lring)",
            Lakara.ASHIRLING: "Benedictive (Ashirling)",
            Lakara.LUNG: "Aorist (Lung)",
        }[self]


SCHOOL_LAKARAS: Tuple[Lakara, ...] = (
    Lakara.LAT,
    Lakara.LRIT,
    Lakara.LANG,
    Lakara.LOT,
    Lakara.VIDHILING,
)

ALL_LAKARAS: Tuple[Lakara, ...] = tuple(Lakara)


class Purusha(str, Enum):
    """Sanskrit grammatical person."""

    PRATHAMA = "प्रथम पुरुष"   # Third person (सः / तौ / ते)
    MADHYAMA = "मध्यम पुरुष"   # Second person (त्वम् / युवाम् / यूयम्)
    UTTAMA = "उत्तम पुरुष"     # First person (अहम् / आवाम् / वयम्)


class Vacana(str, Enum):
    """Sanskrit grammatical number."""

    EKAVACHANA = "एकवचन"
    DVIVACHANA = "द्विवचन"
    BAHUVACHANA = "बहुवचन"


class Pada(str, Enum):
    """Verb voice / pada."""

    PARASMAIPADA = "परस्मैपद"
    ATMANEPADA = "आत्मनेपद"


class Gana(int, Enum):
    """The 10 Panini verb classes (गण)."""

    BHVADI = 1
    ADADI = 2
    JUHOTYADI = 3
    DIVADI = 4
    SVADI = 5
    TUDADI = 6
    RUDHADI = 7
    TANADI = 8
    KRYADI = 9
    CHURADI = 10


class ItStatus(str, Enum):
    """Presence of intermediate 'इ' (इट्) in Ardhadhatuka forms."""

    SET = "सेट्"
    ANIT = "अनिट्"


@dataclass(frozen=True)
class DhatuSpec:
    """Dynamic specification of a Sanskrit verb root (धातु).

    For standard A-stem classes (Ganas 1, 4, 6, 10), only `root`, `gana`,
    `pada`, and `it_status` are required; stems are derived dynamically.
    Optional override fields let irregular or non-A-stem roots supply
    Paninian stem replacements (e.g., गम् -> गच्छ, भू -> भव्/भू).
    """

    root: str
    meaning: str = ""
    gana: Gana = Gana.BHVADI
    pada: Pada = Pada.PARASMAIPADA
    it_status: ItStatus = ItStatus.SET
    sarvadhatuka_stem: Optional[str] = None      # Override for A-stem (e.g. गच्छ, पश्य, तिष्ठ)
    strong_stem: Optional[str] = None            # For Gana 2/3/5/7/8/9 (e.g. करो, ददा, जाना)
    weak_stem: Optional[str] = None              # For Gana 2/3/5/7/8/9 (e.g. कुर्, दद्, जानी)
    future_base: Optional[str] = None            # Pre-स्य/इष्य base if irregular (e.g. द्रक्ष्, दा, भव्)
    lut_base: Optional[str] = None               # Base before ता/तारौ (e.g. गन्, कर्, भवि)
    lit_strong_stem: Optional[str] = None        # Reduplicated strong Lit stem (e.g. पपाठ, जगाम)
    lit_weak_stem: Optional[str] = None          # Reduplicated weak Lit stem (e.g. पेठ्, जग्म्)
    ashirling_stem: Optional[str] = None         # Pre-यास् / स्य stem override
    lung_aorist_stem: Optional[str] = None       # Pre-augment stem override for Aorist
    irregular_forms: Dict[Tuple[Lakara, Purusha, Vacana], str] = field(default_factory=dict)
