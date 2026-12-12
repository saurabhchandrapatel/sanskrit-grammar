"""Metadata-driven Sanskrit Lakara (लकार) conjugation."""

from .models import (
    ALL_LAKARAS,
    SCHOOL_LAKARAS,
    DhatuSpec,
    Gana,
    ItStatus,
    Lakara,
    Pada,
    Purusha,
    Vacana,
)
from .dhatus import BUILTIN_DHATUS, get_dhatu, list_dhatus, make_dhatu
from .engine import (
    conjugate,
    conjugate_all_lakaras,
    conjugate_table,
    identify_form,
)

__all__ = [
    "ALL_LAKARAS",
    "BUILTIN_DHATUS",
    "DhatuSpec",
    "Gana",
    "ItStatus",
    "Lakara",
    "Pada",
    "Purusha",
    "SCHOOL_LAKARAS",
    "Vacana",
    "conjugate",
    "conjugate_all_lakaras",
    "conjugate_table",
    "get_dhatu",
    "identify_form",
    "list_dhatus",
    "make_dhatu",
]
