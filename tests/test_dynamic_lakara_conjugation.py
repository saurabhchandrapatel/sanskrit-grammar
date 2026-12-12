import unittest

from sanskrit_grammar import (
    DhatuSpec,
    Gana,
    ItStatus,
    Lakara,
    Pada,
    Purusha,
    Vacana,
    conjugate,
    conjugate_all_lakaras,
    conjugate_table,
    conjugate_verb,
    conjugate_verb_all_lakaras,
    generate_sanskrit_word,
    get_dhatu,
    make_dhatu,
)
from sanskrit_grammar.morphology import generate_verb_forms
from sanskrit_grammar.sanskrit_lakar import ALL_LAKARAS


class TestDynamicLakaraConjugation(unittest.TestCase):
    def test_builtin_root_generates_all_lakaras_and_person_number_forms(self):
        spec = get_dhatu("भू")
        forms = conjugate_all_lakaras(spec)

        self.assertEqual(len(forms), len(ALL_LAKARAS))
        self.assertEqual(
            conjugate(spec, Lakara.LAT, Purusha.PRATHAMA, Vacana.EKAVACHANA),
            "भवति",
        )
        self.assertEqual(
            conjugate(spec, Lakara.LRIT, Purusha.PRATHAMA, Vacana.EKAVACHANA),
            "भविष्यति",
        )
        for table in forms.values():
            self.assertEqual(len(table), 3)
            self.assertTrue(all(len(person_forms) == 3 for person_forms in table.values()))

    def test_unknown_regular_root_uses_gana_metadata(self):
        spec = make_dhatu(
            "पठ्",
            gana=Gana.BHVADI,
            pada=Pada.PARASMAIPADA,
            it_status=ItStatus.ANIT,
        )

        self.assertEqual(
            conjugate(spec, Lakara.LAT, Purusha.PRATHAMA, Vacana.EKAVACHANA),
            "पठति",
        )
        self.assertEqual(len(conjugate_all_lakaras(spec)), len(ALL_LAKARAS))

    def test_five_core_lakaras_match_path_paradigms(self):
        spec = make_dhatu(
            "पठ्",
            gana=Gana.BHVADI,
            pada=Pada.PARASMAIPADA,
            it_status=ItStatus.SET,
        )
        persons = (Purusha.PRATHAMA, Purusha.MADHYAMA, Purusha.UTTAMA)
        numbers = (Vacana.EKAVACHANA, Vacana.DVIVACHANA, Vacana.BAHUVACHANA)
        expected = {
            Lakara.LAT: (
                ("पठति", "पठतः", "पठन्ति"),
                ("पठसि", "पठथः", "पठथ"),
                ("पठामि", "पठावः", "पठामः"),
            ),
            Lakara.LANG: (
                ("अपठत्", "अपठताम्", "अपठन्"),
                ("अपठः", "अपठतम्", "अपठत"),
                ("अपठम्", "अपठाव", "अपठाम"),
            ),
            Lakara.LRIT: (
                ("पठिष्यति", "पठिष्यतः", "पठिष्यन्ति"),
                ("पठिष्यसि", "पठिष्यथः", "पठिष्यथ"),
                ("पठिष्यामि", "पठिष्यावः", "पठिष्यामः"),
            ),
            Lakara.LOT: (
                ("पठतु", "पठताम्", "पठन्तु"),
                ("पठ", "पठतम्", "पठत"),
                ("पठानि", "पठाव", "पठाम"),
            ),
            Lakara.VIDHILING: (
                ("पठेत्", "पठेताम्", "पठेयुः"),
                ("पठेः", "पठेतम्", "पठेत"),
                ("पठेयम्", "पठेव", "पठेम"),
            ),
        }

        for lakara, expected_rows in expected.items():
            with self.subTest(lakara=lakara.value):
                table = conjugate_table(spec, lakara)
                for purusha, expected_forms in zip(persons, expected_rows):
                    actual_forms = tuple(table[purusha][vacana] for vacana in numbers)
                    self.assertEqual(actual_forms, expected_forms)

    def test_existing_apis_accept_metadata_specs(self):
        spec = get_dhatu("भू")
        self.assertEqual(
            conjugate_verb("भू", "लट्", "p", profile=spec)[
                "प्रथमपुरुषः (Third Person)"
            ],
            ["भवति", "भवतः", "भवन्ति"],
        )
        self.assertEqual(
            conjugate_verb_all_lakaras("भू", "p", profile=spec)["लट्"][
                "प्रथमपुरुषः (Third Person)"
            ],
            ["भवति", "भवतः", "भवन्ति"],
        )
        self.assertEqual(
            generate_verb_forms("भू", "p", "lat", profile=spec)["प्रथम"]["एकवचन"],
            "भवति",
        )
        self.assertEqual(
            generate_sanskrit_word(
                "भू", "lrit", "प्रथम", "एकवचन", "p", profile=spec
            ),
            "भविष्यति",
        )

    def test_legacy_single_form_and_atmanepada_are_supported(self):
        self.assertEqual(
            conjugate_verb_all_lakaras("भू", "p", profile=get_dhatu("भू"))["लट्"][
                "प्रथमपुरुषः (Third Person)"
            ][0],
            "भवति",
        )
        self.assertEqual(
            conjugate(get_dhatu("सेव्"), Lakara.LAT, Purusha.PRATHAMA, Vacana.EKAVACHANA),
            "सेवते",
        )

    def test_profile_must_match_root_and_pada(self):
        spec = get_dhatu("भू")
        with self.assertRaisesRegex(ValueError, "profile root"):
            conjugate_verb("गम्", "लट्", "p", profile=spec)
        with self.assertRaisesRegex(ValueError, "profile pada"):
            conjugate_verb("भू", "लट्", "a", profile=spec)
        with self.assertRaisesRegex(TypeError, "DhatuSpec"):
            conjugate_verb("भू", "लट्", "p", profile={"root": "भू"})

    def test_custom_stem_override_is_used(self):
        spec = DhatuSpec(
            root="पठ्",
            gana=Gana.BHVADI,
            pada=Pada.PARASMAIPADA,
            sarvadhatuka_stem="लिख",
        )
        self.assertEqual(
            conjugate(spec, Lakara.LAT, Purusha.PRATHAMA, Vacana.EKAVACHANA),
            "लिखति",
        )


if __name__ == "__main__":
    unittest.main()
