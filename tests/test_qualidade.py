import copy
import unittest
from pathlib import Path

from analysis.qualidade import read_checked, validate_records

ROOT = Path(__file__).resolve().parents[1]


class QualityTests(unittest.TestCase):
    def setUp(self):
        self.rows = read_checked(ROOT / "analysis/dados.csv")

    def rejects(self, key, value, pattern, index=0):
        rows = copy.deepcopy(self.rows)
        rows[index][key] = value
        with self.assertRaisesRegex(ValueError, pattern):
            validate_records(rows)

    def test_snapshot(self):
        self.assertEqual(len(self.rows), 6)
        self.assertEqual(validate_records(self.rows), self.rows)

    def test_duplicate_id(self):
        self.rejects("id", self.rows[1]["id"], "duplicado")

    def test_duplicate_group(self):
        self.rejects("subgrupo", "Mulheres", "combinação")

    def test_mixed_period(self):
        self.rejects("periodo", "2017–2019", "períodos diferentes")

    def test_mixed_unit(self):
        self.rejects("unidade", "meses", "unidades incompatíveis")

    def test_missing_provenance(self):
        self.rejects("url", "", "sem período, fonte ou URL")

    def test_insecure_provenance(self):
        self.rejects("url", "javascript:alert(1)", "sem período, fonte ou URL")

    def test_malformed_value(self):
        self.rejects("valor", "inválido", "não numérico")

    def test_nonfinite_value(self):
        self.rejects("valor", "NaN", "positivo e finito")

    def test_negative_value(self):
        self.rejects("valor", "-1", "positivo e finito")

    def test_missing_group(self):
        with self.assertRaisesRegex(ValueError, "combinação"):
            validate_records(self.rows[1:])

    def test_draft_allowed_with_pending_metadata(self):
        rows = copy.deepcopy(self.rows)
        rows[0].update(status="bruta", periodo="", fonte="", url="")
        validate_records(rows)
