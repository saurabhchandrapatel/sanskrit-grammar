"""Dynamic Panini-rule-driven Sanskrit Lakara conjugation engine."""

from __future__ import annotations

from typing import Dict, Iterable, List, Optional, Tuple

from .dhatus import BUILTIN_DHATUS, get_dhatu
from .models import (
    ALL_LAKARAS,
    DhatuSpec,
    Gana,
    ItStatus,
    Lakara,
    Pada,
    Purusha,
    Vacana,
)
from .phonology import (
    INDEPENDENT_VOWELS,
    VIRAMA,
    VRIDDHI_MAP,
    apply_at_augment,
    apply_guna_to_root,
    apply_natva,
    apply_sandhi_before_a,
    apply_shatva_to_sya,
    attach_suffix,
    attach_suffix_to_a_stem,
    compose,
    decompose,
    reduplicate_root,
)

PURUSHA_ORDER: Tuple[Purusha, ...] = (
    Purusha.PRATHAMA,
    Purusha.MADHYAMA,
    Purusha.UTTAMA,
)
VACANA_ORDER: Tuple[Vacana, ...] = (
    Vacana.EKAVACHANA,
    Vacana.DVIVACHANA,
    Vacana.BAHUVACHANA,
)

# Suffix tables for अ-ending stems (Ganas 1, 4, 6, 10, plus Lrit/Lring!)
LAT_PARASMAI_A: Dict[Tuple[Purusha, Vacana], str] = {
    (Purusha.PRATHAMA, Vacana.EKAVACHANA): "ति",
    (Purusha.PRATHAMA, Vacana.DVIVACHANA): "तः",
    (Purusha.PRATHAMA, Vacana.BAHUVACHANA): "अन्ति",
    (Purusha.MADHYAMA, Vacana.EKAVACHANA): "सि",
    (Purusha.MADHYAMA, Vacana.DVIVACHANA): "थः",
    (Purusha.MADHYAMA, Vacana.BAHUVACHANA): "थ",
    (Purusha.UTTAMA, Vacana.EKAVACHANA): "आमि",
    (Purusha.UTTAMA, Vacana.DVIVACHANA): "आवः",
    (Purusha.UTTAMA, Vacana.BAHUVACHANA): "आमः",
}

LAT_ATMANE_A: Dict[Tuple[Purusha, Vacana], str] = {
    (Purusha.PRATHAMA, Vacana.EKAVACHANA): "ते",
    (Purusha.PRATHAMA, Vacana.DVIVACHANA): "इते",
    (Purusha.PRATHAMA, Vacana.BAHUVACHANA): "अन्ते",
    (Purusha.MADHYAMA, Vacana.EKAVACHANA): "से",
    (Purusha.MADHYAMA, Vacana.DVIVACHANA): "इथे",
    (Purusha.MADHYAMA, Vacana.BAHUVACHANA): "ध्वे",
    (Purusha.UTTAMA, Vacana.EKAVACHANA): "ए",
    (Purusha.UTTAMA, Vacana.DVIVACHANA): "आवहे",
    (Purusha.UTTAMA, Vacana.BAHUVACHANA): "आमहे",
}

LANG_PARASMAI_A: Dict[Tuple[Purusha, Vacana], str] = {
    (Purusha.PRATHAMA, Vacana.EKAVACHANA): "त्",
    (Purusha.PRATHAMA, Vacana.DVIVACHANA): "ताम्",
    (Purusha.PRATHAMA, Vacana.BAHUVACHANA): "अन्",
    (Purusha.MADHYAMA, Vacana.EKAVACHANA): "ः",
    (Purusha.MADHYAMA, Vacana.DVIVACHANA): "तम्",
    (Purusha.MADHYAMA, Vacana.BAHUVACHANA): "त",
    (Purusha.UTTAMA, Vacana.EKAVACHANA): "अम्",
    (Purusha.UTTAMA, Vacana.DVIVACHANA): "आव",
    (Purusha.UTTAMA, Vacana.BAHUVACHANA): "आम",
}

LANG_ATMANE_A: Dict[Tuple[Purusha, Vacana], str] = {
    (Purusha.PRATHAMA, Vacana.EKAVACHANA): "त",
    (Purusha.PRATHAMA, Vacana.DVIVACHANA): "इताम्",
    (Purusha.PRATHAMA, Vacana.BAHUVACHANA): "अन्त",
    (Purusha.MADHYAMA, Vacana.EKAVACHANA): "थाः",
    (Purusha.MADHYAMA, Vacana.DVIVACHANA): "इथाम्",
    (Purusha.MADHYAMA, Vacana.BAHUVACHANA): "ध्वम्",
    (Purusha.UTTAMA, Vacana.EKAVACHANA): "ए",
    (Purusha.UTTAMA, Vacana.DVIVACHANA): "आवहि",
    (Purusha.UTTAMA, Vacana.BAHUVACHANA): "आमहि",
}

LOT_PARASMAI_A: Dict[Tuple[Purusha, Vacana], str] = {
    (Purusha.PRATHAMA, Vacana.EKAVACHANA): "तु",
    (Purusha.PRATHAMA, Vacana.DVIVACHANA): "ताम्",
    (Purusha.PRATHAMA, Vacana.BAHUVACHANA): "अन्तु",
    (Purusha.MADHYAMA, Vacana.EKAVACHANA): "",
    (Purusha.MADHYAMA, Vacana.DVIVACHANA): "तम्",
    (Purusha.MADHYAMA, Vacana.BAHUVACHANA): "त",
    (Purusha.UTTAMA, Vacana.EKAVACHANA): "आनि",
    (Purusha.UTTAMA, Vacana.DVIVACHANA): "आव",
    (Purusha.UTTAMA, Vacana.BAHUVACHANA): "आम",
}

LOT_ATMANE_A: Dict[Tuple[Purusha, Vacana], str] = {
    (Purusha.PRATHAMA, Vacana.EKAVACHANA): "ताम्",
    (Purusha.PRATHAMA, Vacana.DVIVACHANA): "इताम्",
    (Purusha.PRATHAMA, Vacana.BAHUVACHANA): "अन्ताम्",
    (Purusha.MADHYAMA, Vacana.EKAVACHANA): "स्व",
    (Purusha.MADHYAMA, Vacana.DVIVACHANA): "इथाम्",
    (Purusha.MADHYAMA, Vacana.BAHUVACHANA): "ध्वम्",
    (Purusha.UTTAMA, Vacana.EKAVACHANA): "ऐ",
    (Purusha.UTTAMA, Vacana.DVIVACHANA): "आवहै",
    (Purusha.UTTAMA, Vacana.BAHUVACHANA): "आमहै",
}

VIDHILING_PARASMAI_A: Dict[Tuple[Purusha, Vacana], str] = {
    (Purusha.PRATHAMA, Vacana.EKAVACHANA): "इत्",
    (Purusha.PRATHAMA, Vacana.DVIVACHANA): "इताम्",
    (Purusha.PRATHAMA, Vacana.BAHUVACHANA): "इयुः",
    (Purusha.MADHYAMA, Vacana.EKAVACHANA): "इः",
    (Purusha.MADHYAMA, Vacana.DVIVACHANA): "इतम्",
    (Purusha.MADHYAMA, Vacana.BAHUVACHANA): "इत",
    (Purusha.UTTAMA, Vacana.EKAVACHANA): "इयम्",
    (Purusha.UTTAMA, Vacana.DVIVACHANA): "इव",
    (Purusha.UTTAMA, Vacana.BAHUVACHANA): "इम",
}

VIDHILING_ATMANE_A: Dict[Tuple[Purusha, Vacana], str] = {
    (Purusha.PRATHAMA, Vacana.EKAVACHANA): "इत",
    (Purusha.PRATHAMA, Vacana.DVIVACHANA): "इयाताम्",
    (Purusha.PRATHAMA, Vacana.BAHUVACHANA): "इरन्",
    (Purusha.MADHYAMA, Vacana.EKAVACHANA): "इथाः",
    (Purusha.MADHYAMA, Vacana.DVIVACHANA): "इयाथाम्",
    (Purusha.MADHYAMA, Vacana.BAHUVACHANA): "इध्वम्",
    (Purusha.UTTAMA, Vacana.EKAVACHANA): "इय",
    (Purusha.UTTAMA, Vacana.DVIVACHANA): "इवहि",
    (Purusha.UTTAMA, Vacana.BAHUVACHANA): "इमहि",
}

LUT_PARASMAI_ENDINGS: Dict[Tuple[Purusha, Vacana], str] = {
    (Purusha.PRATHAMA, Vacana.EKAVACHANA): "ता",
    (Purusha.PRATHAMA, Vacana.DVIVACHANA): "तारौ",
    (Purusha.PRATHAMA, Vacana.BAHUVACHANA): "तारः",
    (Purusha.MADHYAMA, Vacana.EKAVACHANA): "तासि",
    (Purusha.MADHYAMA, Vacana.DVIVACHANA): "तास्थः",
    (Purusha.MADHYAMA, Vacana.BAHUVACHANA): "तास्थ",
    (Purusha.UTTAMA, Vacana.EKAVACHANA): "तास्मि",
    (Purusha.UTTAMA, Vacana.DVIVACHANA): "तास्वः",
    (Purusha.UTTAMA, Vacana.BAHUVACHANA): "तास्मः",
}

LUT_ATMANE_ENDINGS: Dict[Tuple[Purusha, Vacana], str] = {
    (Purusha.PRATHAMA, Vacana.EKAVACHANA): "ता",
    (Purusha.PRATHAMA, Vacana.DVIVACHANA): "तारौ",
    (Purusha.PRATHAMA, Vacana.BAHUVACHANA): "तारः",
    (Purusha.MADHYAMA, Vacana.EKAVACHANA): "तासे",
    (Purusha.MADHYAMA, Vacana.DVIVACHANA): "तासाथे",
    (Purusha.MADHYAMA, Vacana.BAHUVACHANA): "ताध्वे",
    (Purusha.UTTAMA, Vacana.EKAVACHANA): "ताहे",
    (Purusha.UTTAMA, Vacana.DVIVACHANA): "तास्वहे",
    (Purusha.UTTAMA, Vacana.BAHUVACHANA): "तास्महे",
}

ASHIRLING_PARASMAI_ENDINGS: Dict[Tuple[Purusha, Vacana], str] = {
    (Purusha.PRATHAMA, Vacana.EKAVACHANA): "यात्",
    (Purusha.PRATHAMA, Vacana.DVIVACHANA): "यास्ताम्",
    (Purusha.PRATHAMA, Vacana.BAHUVACHANA): "यासुः",
    (Purusha.MADHYAMA, Vacana.EKAVACHANA): "याः",
    (Purusha.MADHYAMA, Vacana.DVIVACHANA): "यास्तम्",
    (Purusha.MADHYAMA, Vacana.BAHUVACHANA): "यास्त",
    (Purusha.UTTAMA, Vacana.EKAVACHANA): "यासम्",
    (Purusha.UTTAMA, Vacana.DVIVACHANA): "यास्व",
    (Purusha.UTTAMA, Vacana.BAHUVACHANA): "यास्म",
}

ASHIRLING_ATMANE_ENDINGS: Dict[Tuple[Purusha, Vacana], str] = {
    (Purusha.PRATHAMA, Vacana.EKAVACHANA): "सीष्ट",
    (Purusha.PRATHAMA, Vacana.DVIVACHANA): "सीयास्ताम्",
    (Purusha.PRATHAMA, Vacana.BAHUVACHANA): "सीरन्",
    (Purusha.MADHYAMA, Vacana.EKAVACHANA): "सीष्ठाः",
    (Purusha.MADHYAMA, Vacana.DVIVACHANA): "सीयास्थाम्",
    (Purusha.MADHYAMA, Vacana.BAHUVACHANA): "सीध्वम्",
    (Purusha.UTTAMA, Vacana.EKAVACHANA): "सीय",
    (Purusha.UTTAMA, Vacana.DVIVACHANA): "सीवहि",
    (Purusha.UTTAMA, Vacana.BAHUVACHANA): "सीमहि",
}

NON_A_LAT_PARASMAI: Dict[Tuple[Purusha, Vacana], Tuple[bool, str]] = {
    (Purusha.PRATHAMA, Vacana.EKAVACHANA): (True, "ति"),
    (Purusha.PRATHAMA, Vacana.DVIVACHANA): (False, "तः"),
    (Purusha.PRATHAMA, Vacana.BAHUVACHANA): (False, "अन्ति"),
    (Purusha.MADHYAMA, Vacana.EKAVACHANA): (True, "सि"),
    (Purusha.MADHYAMA, Vacana.DVIVACHANA): (False, "थः"),
    (Purusha.MADHYAMA, Vacana.BAHUVACHANA): (False, "थ"),
    (Purusha.UTTAMA, Vacana.EKAVACHANA): (True, "मि"),
    (Purusha.UTTAMA, Vacana.DVIVACHANA): (False, "वः"),
    (Purusha.UTTAMA, Vacana.BAHUVACHANA): (False, "मः"),
}

NON_A_LANG_PARASMAI: Dict[Tuple[Purusha, Vacana], Tuple[bool, str]] = {
    (Purusha.PRATHAMA, Vacana.EKAVACHANA): (True, "त्"),
    (Purusha.PRATHAMA, Vacana.DVIVACHANA): (False, "ताम्"),
    (Purusha.PRATHAMA, Vacana.BAHUVACHANA): (False, "अन्"),
    (Purusha.MADHYAMA, Vacana.EKAVACHANA): (True, "ः"),
    (Purusha.MADHYAMA, Vacana.DVIVACHANA): (False, "तम्"),
    (Purusha.MADHYAMA, Vacana.BAHUVACHANA): (False, "त"),
    (Purusha.UTTAMA, Vacana.EKAVACHANA): (True, "अम्"),
    (Purusha.UTTAMA, Vacana.DVIVACHANA): (False, "व"),
    (Purusha.UTTAMA, Vacana.BAHUVACHANA): (False, "म"),
}

NON_A_LOT_PARASMAI: Dict[Tuple[Purusha, Vacana], Tuple[bool, str]] = {
    (Purusha.PRATHAMA, Vacana.EKAVACHANA): (True, "तु"),
    (Purusha.PRATHAMA, Vacana.DVIVACHANA): (False, "ताम्"),
    (Purusha.PRATHAMA, Vacana.BAHUVACHANA): (False, "अन्तु"),
    (Purusha.MADHYAMA, Vacana.EKAVACHANA): (False, "हि"),
    (Purusha.MADHYAMA, Vacana.DVIVACHANA): (False, "तम्"),
    (Purusha.MADHYAMA, Vacana.BAHUVACHANA): (False, "त"),
    (Purusha.UTTAMA, Vacana.EKAVACHANA): (True, "आनि"),
    (Purusha.UTTAMA, Vacana.DVIVACHANA): (True, "आव"),
    (Purusha.UTTAMA, Vacana.BAHUVACHANA): (True, "आम"),
}


def _derive_sarvadhatuka_a_stem(spec: DhatuSpec) -> str:
    """Derive the अ-ending Sarvadhatuka stem for Ganas 1, 4, 6, 10."""
    if spec.sarvadhatuka_stem:
        return spec.sarvadhatuka_stem

    if spec.gana == Gana.BHVADI:
        guna = apply_guna_to_root(spec.root)
        return apply_sandhi_before_a(guna)

    if spec.gana == Gana.DIVADI:
        toks = decompose(spec.root)
        return compose(toks + ["य", "अ"])

    if spec.gana == Gana.TUDADI:
        return apply_sandhi_before_a(spec.root)

    if spec.gana == Gana.CHURADI:
        guna = apply_guna_to_root(spec.root)
        toks = decompose(guna)
        if toks and toks[-1] in ("ए", "ओ"):
            stem_base = apply_sandhi_before_a(guna)
            return compose(decompose(stem_base)[:-1] + ["अ", "य", "अ"])
        return compose(toks + ["अ", "य", "अ"])

    return apply_sandhi_before_a(spec.root)


def _derive_ardhadhatuka_base(spec: DhatuSpec) -> str:
    """Derive pre-स्य/ता base for Lrit, Lut, Lring."""
    if spec.gana == Gana.CHURADI:
        a_stem = _derive_sarvadhatuka_a_stem(spec)
        # चोरय -> चोरय् + इ
        toks = decompose(a_stem)
        if toks and toks[-1] == "अ":
            toks = toks[:-1]
        return compose(toks + ["इ"])

    guna = apply_guna_to_root(spec.root)
    toks = decompose(guna)
    # Handle vowel-final guṇa before इ (e.g. भू -> भो -> भव् + इ -> भवि)
    if spec.it_status == ItStatus.SET:
        if toks and toks[-1] in ("ए", "ओ", "ऐ", "औ"):
            sandhi_a = apply_sandhi_before_a(guna)
            t2 = decompose(sandhi_a)
            return compose(t2[:-1] + ["इ"])
        return compose(toks + ["इ"])
    return guna


def _derive_lrit_stem(spec: DhatuSpec) -> str:
    """Build the future stem from root-specific or regular ardhadhatuka data."""
    base = spec.future_base or _derive_ardhadhatuka_base(spec)
    return apply_shatva_to_sya(base)


def _derive_lut_base(spec: DhatuSpec) -> str:
    """Choose the periphrastic-future base for a dhatu."""
    if spec.lut_base:
        return spec.lut_base
    return _derive_ardhadhatuka_base(spec)


def _derive_lit_form(spec: DhatuSpec, purusha: Purusha, vacana: Vacana) -> str:
    """Generate the perfect form, using configured stems or basic reduplication."""
    # Gana 10 Churadi uses periphrastic Lit (आम + आस)
    if spec.gana == Gana.CHURADI:
        a_stem = _derive_sarvadhatuka_a_stem(spec)
        toks = decompose(a_stem)
        if toks and toks[-1] == "अ":
            toks = toks[:-1]
        am_stem = compose(toks + ["आ", "म"])
        as_lit = _conjugate_lit_simple(
            strong="आस",
            weak="आस्",
            ends_in_aa=False,
            pada=Pada.PARASMAIPADA,
            it_status=ItStatus.SET,
            purusha=purusha,
            vacana=vacana,
        )
        return am_stem + as_lit

    strong = spec.lit_strong_stem
    weak = spec.lit_weak_stem
    root_toks = decompose(spec.root)
    ends_in_aa = bool(root_toks and root_toks[-1] == "आ")

    if not strong:
        red = reduplicate_root(spec.root)
        red_toks = decompose(red)
        # Apply vṛddhi/long vowel in strong stem for penultimate 'अ'
        if len(red_toks) >= 2 and red_toks[-2] == "अ":
            strong_toks = red_toks[:-2] + ["आ", red_toks[-1]]
            strong = compose(strong_toks)
        elif ends_in_aa:
            strong = compose(red_toks[:-1] + ["औ"])
        else:
            strong = red
    if not weak:
        weak = reduplicate_root(spec.root)

    return _conjugate_lit_simple(
        strong=strong,
        weak=weak,
        ends_in_aa=ends_in_aa,
        pada=spec.pada,
        it_status=spec.it_status,
        purusha=purusha,
        vacana=vacana,
    )


def _conjugate_lit_simple(
    *,
    strong: str,
    weak: str,
    ends_in_aa: bool,
    pada: Pada,
    it_status: ItStatus,
    purusha: Purusha,
    vacana: Vacana,
) -> str:
    """Join perfect strong or weak stems with the selected person-number ending."""
    if pada == Pada.PARASMAIPADA:
        if purusha == Purusha.PRATHAMA and vacana == Vacana.EKAVACHANA:
            return compose(decompose(strong) + (["औ"] if ends_in_aa and not strong.endswith("औ") else ["अ"])) if not strong.endswith(("अ", "आ", "औ")) else strong
        if purusha == Purusha.UTTAMA and vacana == Vacana.EKAVACHANA:
            if ends_in_aa:
                return strong
            return strong if strong.endswith(("अ", "आ")) else compose(decompose(strong) + ["अ"])
        if purusha == Purusha.MADHYAMA and vacana == Vacana.EKAVACHANA:
            suf = "इथ" if it_status == ItStatus.SET else "थ"
            return attach_suffix(weak, suf)

        endings = {
            (Purusha.PRATHAMA, Vacana.DVIVACHANA): "अतुः",
            (Purusha.PRATHAMA, Vacana.BAHUVACHANA): "उः",
            (Purusha.MADHYAMA, Vacana.DVIVACHANA): "अथुः",
            (Purusha.MADHYAMA, Vacana.BAHUVACHANA): "अ",
            (Purusha.UTTAMA, Vacana.DVIVACHANA): "इव" if it_status == ItStatus.SET else "व",
            (Purusha.UTTAMA, Vacana.BAHUVACHANA): "इम" if it_status == ItStatus.SET else "म",
        }
        return attach_suffix(weak, endings[(purusha, vacana)])

    # Atmanepada Lit
    endings_atm = {
        (Purusha.PRATHAMA, Vacana.EKAVACHANA): "ए",
        (Purusha.PRATHAMA, Vacana.DVIVACHANA): "आते",
        (Purusha.PRATHAMA, Vacana.BAHUVACHANA): "इरे",
        (Purusha.MADHYAMA, Vacana.EKAVACHANA): "इषे" if it_status == ItStatus.SET else "षे",
        (Purusha.MADHYAMA, Vacana.DVIVACHANA): "आथे",
        (Purusha.MADHYAMA, Vacana.BAHUVACHANA): "इध्वे" if it_status == ItStatus.SET else "ध्वे",
        (Purusha.UTTAMA, Vacana.EKAVACHANA): "ए",
        (Purusha.UTTAMA, Vacana.DVIVACHANA): "इवहे" if it_status == ItStatus.SET else "वहे",
        (Purusha.UTTAMA, Vacana.BAHUVACHANA): "इमहे" if it_status == ItStatus.SET else "महे",
    }
    return attach_suffix(weak, endings_atm[(purusha, vacana)])


def _derive_lung_form(spec: DhatuSpec, purusha: Purusha, vacana: Vacana) -> str:
    """Derive Aorist (लुङ्) form dynamically."""
    if spec.lung_aorist_stem:
        aor_stem = spec.lung_aorist_stem
        aug = apply_at_augment(aor_stem)
        # If ends in 'अ' (e.g., गम् -> अगम) use thematic aorist endings
        if decompose(aug)[-1] == "अ":
            suffix = LANG_PARASMAI_A[(purusha, vacana)]
            return attach_suffix_to_a_stem(aug, suffix)
        # Root aorist like भू -> अभूत् / अभूताम् / अभूवन्
        if aor_stem == "भू":
            forms = {
                (Purusha.PRATHAMA, Vacana.EKAVACHANA): "अभूत्",
                (Purusha.PRATHAMA, Vacana.DVIVACHANA): "अभूताम्",
                (Purusha.PRATHAMA, Vacana.BAHUVACHANA): "अभूवन्",
                (Purusha.MADHYAMA, Vacana.EKAVACHANA): "अभूः",
                (Purusha.MADHYAMA, Vacana.DVIVACHANA): "अभूतम्",
                (Purusha.MADHYAMA, Vacana.BAHUVACHANA): "अभूत",
                (Purusha.UTTAMA, Vacana.EKAVACHANA): "अभूवम्",
                (Purusha.UTTAMA, Vacana.DVIVACHANA): "अभूव",
                (Purusha.UTTAMA, Vacana.BAHUVACHANA): "अभूम",
            }
            return forms[(purusha, vacana)]
        # Sigmatic stem like कार्ष् (कृ -> अकार्षीत्)
        sig_endings = {
            (Purusha.PRATHAMA, Vacana.EKAVACHANA): "ईत्",
            (Purusha.PRATHAMA, Vacana.DVIVACHANA): "ताम्",
            (Purusha.PRATHAMA, Vacana.BAHUVACHANA): "उः",
            (Purusha.MADHYAMA, Vacana.EKAVACHANA): "ईः",
            (Purusha.MADHYAMA, Vacana.DVIVACHANA): "तम्",
            (Purusha.MADHYAMA, Vacana.BAHUVACHANA): "त",
            (Purusha.UTTAMA, Vacana.EKAVACHANA): "अम्",
            (Purusha.UTTAMA, Vacana.DVIVACHANA): "व",
            (Purusha.UTTAMA, Vacana.BAHUVACHANA): "म",
        }
        return attach_suffix(aug, sig_endings[(purusha, vacana)])

    # Regular Seṭ Parasmaipada (इष् aorist: अ + root + ईत्/इष्टाम्/इषुः)
    base_root = _derive_sarvadhatuka_a_stem(spec) if spec.gana == Gana.CHURADI else apply_guna_to_root(spec.root)
    if spec.gana == Gana.CHURADI:
        toks = decompose(base_root)
        base_root = compose(toks[:-1]) if toks and toks[-1] == "अ" else base_root
    aug = apply_at_augment(base_root)

    if spec.pada == Pada.PARASMAIPADA:
        is_endings = {
            (Purusha.PRATHAMA, Vacana.EKAVACHANA): "ईत्",
            (Purusha.PRATHAMA, Vacana.DVIVACHANA): "इष्टाम्",
            (Purusha.PRATHAMA, Vacana.BAHUVACHANA): "इषुः",
            (Purusha.MADHYAMA, Vacana.EKAVACHANA): "ईः",
            (Purusha.MADHYAMA, Vacana.DVIVACHANA): "इष्टम्",
            (Purusha.MADHYAMA, Vacana.BAHUVACHANA): "इष्ट",
            (Purusha.UTTAMA, Vacana.EKAVACHANA): "इषम्",
            (Purusha.UTTAMA, Vacana.DVIVACHANA): "इष्व",
            (Purusha.UTTAMA, Vacana.BAHUVACHANA): "इष्म",
        }
        return attach_suffix(aug, is_endings[(purusha, vacana)])

    # Regular Ātmanepada Seṭ (इष् aorist: अ + guṇa + इष्ट/इषाताम्/इषत...)
    atm_is_endings = {
        (Purusha.PRATHAMA, Vacana.EKAVACHANA): "इष्ट",
        (Purusha.PRATHAMA, Vacana.DVIVACHANA): "इषाताम्",
        (Purusha.PRATHAMA, Vacana.BAHUVACHANA): "इषत",
        (Purusha.MADHYAMA, Vacana.EKAVACHANA): "इष्ठाः",
        (Purusha.MADHYAMA, Vacana.DVIVACHANA): "इषाथाम्",
        (Purusha.MADHYAMA, Vacana.BAHUVACHANA): "इध्वम्",
        (Purusha.UTTAMA, Vacana.EKAVACHANA): "इषि",
        (Purusha.UTTAMA, Vacana.DVIVACHANA): "इष्वहि",
        (Purusha.UTTAMA, Vacana.BAHUVACHANA): "इष्महि",
    }
    return attach_suffix(aug, atm_is_endings[(purusha, vacana)])


def _conjugate_a_stem_lakara(
    stem: str,
    pada: Pada,
    lakara: Lakara,
    purusha: Purusha,
    vacana: Vacana,
) -> str:
    """Conjugate an अ-ending stem for Lat, Lang, Lot, Vidhiling, Lrit, or Lring."""
    key = (purusha, vacana)
    if lakara in (Lakara.LAT, Lakara.LRIT):
        table = LAT_PARASMAI_A if pada == Pada.PARASMAIPADA else LAT_ATMANE_A
        return attach_suffix_to_a_stem(stem, table[key])

    if lakara in (Lakara.LANG, Lakara.LRING):
        aug_stem = apply_at_augment(stem)
        table = LANG_PARASMAI_A if pada == Pada.PARASMAIPADA else LANG_ATMANE_A
        return attach_suffix_to_a_stem(aug_stem, table[key])

    if lakara == Lakara.LOT:
        table = LOT_PARASMAI_A if pada == Pada.PARASMAIPADA else LOT_ATMANE_A
        form = attach_suffix_to_a_stem(stem, table[key])
        if pada == Pada.PARASMAIPADA and key == (Purusha.UTTAMA, Vacana.EKAVACHANA):
            form = apply_natva(form)
        return form

    if lakara == Lakara.VIDHILING:
        table = VIDHILING_PARASMAI_A if pada == Pada.PARASMAIPADA else VIDHILING_ATMANE_A
        return attach_suffix_to_a_stem(stem, table[key])

    raise ValueError(f"Unsupported A-stem lakara: {lakara}")


def _conjugate_non_a_sarvadhatuka(
    spec: DhatuSpec,
    lakara: Lakara,
    purusha: Purusha,
    vacana: Vacana,
) -> str:
    """Conjugate strong/weak stem classes (Ganas 2, 3, 5, 7, 8, 9)."""
    key = (purusha, vacana)
    strong = spec.strong_stem or spec.root
    weak = spec.weak_stem or spec.root

    if lakara == Lakara.LAT:
        is_strong, suf = NON_A_LAT_PARASMAI[key]
        return attach_suffix(strong if is_strong else weak, suf)

    if lakara == Lakara.LANG:
        is_strong, suf = NON_A_LANG_PARASMAI[key]
        aug = apply_at_augment(strong if is_strong else weak)
        return attach_suffix(aug, suf)

    if lakara == Lakara.LOT:
        is_strong, suf = NON_A_LOT_PARASMAI[key]
        form = attach_suffix(strong if is_strong else weak, suf)
        if key == (Purusha.UTTAMA, Vacana.EKAVACHANA):
            form = apply_natva(form)
        return form

    if lakara == Lakara.VIDHILING:
        return attach_suffix(weak, "या" + VIDHILING_PARASMAI_A[key].lstrip("इ"))

    raise ValueError(f"Unsupported non-A Sarvadhatuka lakara: {lakara}")


def conjugate(
    dhatu: str | DhatuSpec,
    lakara: Lakara,
    purusha: Purusha,
    vacana: Vacana,
) -> str:
    """Dynamically conjugate a Sanskrit Dhatu for a single (Lakara, Purusha, Vacana)."""
    spec = get_dhatu(dhatu)
    key = (lakara, purusha, vacana)

    if key in spec.irregular_forms:
        return spec.irregular_forms[key]

    # 1. Sarvadhatuka Lakaras
    if lakara in (Lakara.LAT, Lakara.LANG, Lakara.LOT, Lakara.VIDHILING):
        if spec.gana in (Gana.BHVADI, Gana.DIVADI, Gana.TUDADI, Gana.CHURADI):
            stem = _derive_sarvadhatuka_a_stem(spec)
            return _conjugate_a_stem_lakara(stem, spec.pada, lakara, purusha, vacana)
        return _conjugate_non_a_sarvadhatuka(spec, lakara, purusha, vacana)

    # 2. Lrit & Lring (स्य / इष्य + thematic अ-stem endings)
    if lakara in (Lakara.LRIT, Lakara.LRING):
        lrit_stem = _derive_lrit_stem(spec)
        return _conjugate_a_stem_lakara(lrit_stem, spec.pada, lakara, purusha, vacana)

    # 3. Lut (Periphrastic Future)
    if lakara == Lakara.LUT:
        lut_base = _derive_lut_base(spec)
        endings = LUT_PARASMAI_ENDINGS if spec.pada == Pada.PARASMAIPADA else LUT_ATMANE_ENDINGS
        return attach_suffix(lut_base, endings[(purusha, vacana)])

    # 4. Lit (Perfect)
    if lakara == Lakara.LIT:
        return _derive_lit_form(spec, purusha, vacana)

    # 5. Ashirling (Benedictive)
    if lakara == Lakara.ASHIRLING:
        if spec.pada == Pada.PARASMAIPADA:
            base = spec.ashirling_stem or spec.root
            if spec.gana == Gana.CHURADI and not spec.ashirling_stem:
                a_stem = _derive_sarvadhatuka_a_stem(spec)
                toks = decompose(a_stem)
                base = compose(toks[:-1]) if toks and toks[-1] == "अ" else a_stem
            return attach_suffix(base, ASHIRLING_PARASMAI_ENDINGS[(purusha, vacana)])
        base = spec.ashirling_stem or _derive_ardhadhatuka_base(spec)
        suf = ASHIRLING_ATMANE_ENDINGS[(purusha, vacana)]
        toks = decompose(base)
        if toks and toks[-1] in ("इ", "ई", "उ", "ऊ", "ऋ", "ए", "ओ", "क", "र"):
            suf = "ष" + suf[1:]
        return attach_suffix(base, suf)

    # 6. Lung (Aorist)
    if lakara == Lakara.LUNG:
        return _derive_lung_form(spec, purusha, vacana)

    raise ValueError(f"Unsupported Lakara: {lakara}")


def conjugate_table(
    dhatu: str | DhatuSpec,
    lakara: Lakara,
) -> Dict[Purusha, Dict[Vacana, str]]:
    """Return the 3x3 Purusha x Vacana conjugation matrix for a Dhatu and Lakara."""
    spec = get_dhatu(dhatu)
    return {
        p: {v: conjugate(spec, lakara, p, v) for v in VACANA_ORDER}
        for p in PURUSHA_ORDER
    }


def conjugate_all_lakaras(
    dhatu: str | DhatuSpec,
    lakaras: Iterable[Lakara] = ALL_LAKARAS,
) -> Dict[Lakara, Dict[Purusha, Dict[Vacana, str]]]:
    """Return conjugation tables across all requested Lakaras."""
    spec = get_dhatu(dhatu)
    return {lak: conjugate_table(spec, lak) for lak in lakaras}


def identify_form(
    word: str,
    dhatus: Optional[Iterable[str | DhatuSpec]] = None,
    lakaras: Iterable[Lakara] = ALL_LAKARAS,
) -> List[Tuple[str, Lakara, Purusha, Vacana]]:
    """Identify all (root, Lakara, Purusha, Vacana) tuples producing `word`."""
    target = word.strip()
    candidates = [get_dhatu(d) for d in dhatus] if dhatus is not None else list(BUILTIN_DHATUS.values())
    matches: List[Tuple[str, Lakara, Purusha, Vacana]] = []
    for spec in candidates:
        for lak in lakaras:
            for p in PURUSHA_ORDER:
                for v in VACANA_ORDER:
                    if conjugate(spec, lak, p, v) == target:
                        matches.append((spec.root, lak, p, v))
    return matches
