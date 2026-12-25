import csv
import json
import unittest
from pathlib import Path

import jsonschema
import openpyxl
import yaml

ROOT = Path(__file__).resolve().parents[1]

class ExportTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.doc = json.loads((ROOT / "data/eu-ai-act.checklist.json").read_text())
        cls.rows = {r["ref_id"]: r for r in cls.doc["requirements"] if r["assessable"]}
        cls.ids = {r["ref_id"] for r in cls.doc["requirements"]}

    def test_schema_and_ids(self):
        schema = json.loads((ROOT / "data/eu-ai-act.schema.json").read_text())
        jsonschema.Draft202012Validator(schema, format_checker=jsonschema.FormatChecker()).validate(self.doc)
        self.assertEqual(len(self.rows), 174)
        self.assertEqual(len(self.ids), len(self.doc["requirements"]))
        self.assertEqual(len(self.ids), 219)
        for r in self.rows.values():
            self.assertTrue(set(r["roles"]) <= set(r["matching_roles"]))
            self.assertTrue(set(r["transition_rule_refs"]) <= set(self.doc["transition_rules"]))
            if len(r["application_dates"]) != 1 or r["application_dates"][0]["status"] != "specified":
                self.assertIsNone(r["applies_from"])

    def test_roles_and_dates(self):
        for ref in ("AIA.Art53.1", "AIA.Art53.2", "AIA.Art54.1"):
            r = self.rows[ref]
            self.assertIn("GPAI-SR", r["matching_roles"])
            self.assertEqual([d["date"] for d in r["application_dates"]], ["2025-08-02", "2027-08-02"])
        self.assertIn("PROV", self.rows["AIA.Art50.1"]["matching_roles"])
        self.assertIn("DEP", self.rows["AIA.Art50.4"]["matching_roles"])
        self.assertEqual([d["date"] for d in self.rows["AIA.Art50.2"]["application_dates"]], ["2026-08-02", "2026-12-02"])
        self.assertEqual(self.rows["AIA.Art26.7"]["applies_from"], None)
        self.assertEqual(self.rows["AIA.Art26.12"]["applies_from"], "2027-12-02")
        self.assertEqual(self.rows["AIA.Art4a.1"]["review_status"], "review_required")
        self.assertIn("GPAI-SR", self.rows["AIA.Art4a.1"]["matching_roles"])
        self.assertEqual(self.rows["AIA.Art26.14"]["requirement_type"], "implementation_control")
        self.assertEqual(self.rows["AIA.Art26.14"]["importance"], "recommended")

    def test_csv(self):
        with (ROOT / "dist/csv/eu-ai-act-checklist.csv").open(encoding="utf-8-sig", newline="") as f:
            records = list(csv.DictReader(f))
        self.assertEqual({r["ref_id"] for r in records}, self.ids)
        for c in records:
            if c["assessable"]:
                r = self.rows[c["ref_id"]]
                self.assertEqual(json.loads(c["application_dates"]), r["application_dates"])
                self.assertEqual(c["review_status"], r["review_status"])
                self.assertEqual(c["matching_roles"].split("; "), r["matching_roles"])

    def test_yaml_and_excel(self):
        lib = yaml.safe_load((ROOT / "dist/ciso-assistant/eu-ai-act-2024-1689.yaml").read_text())
        fw = lib["objects"]["frameworks"][0]
        nodes = fw["requirement_nodes"]
        self.assertEqual({n["ref_id"] for n in nodes}, self.ids)
        urns = set()
        groups = {g["ref_id"] for g in fw["implementation_groups_definition"]}
        for node in nodes:
            self.assertNotIn(node["urn"], urns)
            if node["depth"] > 1:
                self.assertIn(node["parent_urn"], urns)
            urns.add(node["urn"])
            if node["assessable"]:
                r = self.rows[node["ref_id"]]
                self.assertTrue(set(node["implementation_groups"]) <= groups)
                self.assertTrue({f"role_{role}" for role in r["matching_roles"]} <= set(node["implementation_groups"]))
                self.assertEqual(node["importance"], r["importance"])
        wb = openpyxl.load_workbook(ROOT / "dist/excel/EU-AI-Act-Compliance-Checklist.xlsx", read_only=True)
        seen = set()
        for sheet in ("Checklist", "Conformity and Monitoring"):
            vals = wb[sheet].values
            keys = next(vals)
            for row in vals:
                item = dict(zip(keys, row))
                ref = item["Ref ID"]
                if ref in self.rows:
                    self.assertNotIn(ref, seen)
                    seen.add(ref)
                    r = self.rows[ref]
                    self.assertEqual(item["Matching role tags"], "; ".join(r["matching_roles"]))
                    self.assertEqual(item["Requirement type"], r["requirement_type"])
                    self.assertEqual(item["Review status"], r["review_status"])
                    self.assertEqual(item["Applicable?"], "Review")
        wb.close()
        self.assertEqual(seen, set(self.rows))

if __name__ == "__main__":
    unittest.main()
