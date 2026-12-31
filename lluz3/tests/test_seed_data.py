#!/usr/bin/env python3
"""Offline consistency checks for LLuz3's curated seed files."""
from __future__ import annotations

import json
import re
import sys
import unicodedata
import unittest
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "poc"))
from export_graph_metta import render  # noqa: E402

SEEDS = ROOT / "seeds"


def read_jsonl(name: str) -> list[dict]:
    path = SEEDS / name
    with path.open(encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


class SeedDataTests(unittest.TestCase):
    def test_graph_records_have_known_sources_and_shapes(self):
        sources = read_jsonl("fuentes.jsonl")
        source_ids = [row["id"] for row in sources]
        self.assertEqual(len(source_ids), len(set(source_ids)))
        known = set(source_ids)

        graph = read_jsonl("grafo.jsonl")
        self.assertEqual(len(graph), 19)
        self.assertEqual(Counter(row["kind"] for row in graph), {
            "wd_claim": 8, "wd_sitelink": 7, "wiki_link": 4,
        })
        for row in graph:
            self.assertIn(row["source"], known, row)
            self.assertIsInstance(row["subject"], str)
            self.assertIsInstance(row["predicate"], str)
            self.assertIsInstance(row["object"], str)
            if row["kind"] == "wd_claim":
                self.assertRegex(row["subject"], r"^Q\d+$")
                self.assertRegex(row["predicate"], r"^P\d+$")
                self.assertRegex(row["object"], r"^Q\d+$")
                self.assertIsInstance(row["reference_count"], int)
                self.assertGreaterEqual(row["reference_count"], 0)

    def test_abstraction_relation_is_present_and_pinned(self):
        graph = read_jsonl("grafo.jsonl")
        self.assertIn(("Q224055", "P1269", "Q21198"), {
            (row["subject"], row["predicate"], row["object"])
            for row in graph if row["kind"] == "wd_claim"
        })
        sources = {row["id"]: row["title"] for row in read_jsonl("fuentes.jsonl")}
        self.assertRegex(sources["wd-Q224055"], r"2581820456")

    def test_lexical_sources_resolve(self):
        source_ids = {row["id"] for row in read_jsonl("fuentes.jsonl")}
        lexical = read_jsonl("lexico.jsonl")
        self.assertEqual(len(lexical), 10)
        for row in lexical:
            self.assertIn(row["source"], source_ids, row)

    def test_train_and_eval_spans_preserve_codepoints_and_utf8(self):
        rows = read_jsonl("train.jsonl") + read_jsonl("eval.jsonl")
        ids = [row["id"] for row in rows]
        self.assertEqual(len(ids), 24)
        self.assertEqual(len(ids), len(set(ids)))
        for row in rows:
            text = row["text"]
            start, end = row["codepoints"]
            byte_start, byte_end = row["utf8"]
            self.assertEqual(text[start:end], row["span"], row["id"])
            raw = text.encode("utf-8")
            self.assertEqual(raw[byte_start:byte_end].decode("utf-8"), row["span"], row["id"])
            self.assertEqual(row["span_nfc"], unicodedata.normalize("NFC", row["span"]))
            target = row["target"]
            self.assertIn(target["action"], {"qid", "outside_pair", "abstain"})
            if target["action"] == "abstain":
                self.assertIsNone(target["value"])
            else:
                self.assertIsInstance(target["value"], str)

    def test_ambiguous_marcos_case_abstains(self):
        row = next(row for row in read_jsonl("eval.jsonl") if row["id"] == "eval-05")
        self.assertEqual(row["span"], "marcos")
        self.assertEqual(row["target"], {"action": "abstain", "value": None})

    def test_generated_metta_matches_seed_and_has_queries(self):
        checked_in = (ROOT / "poc" / "graph_seed.metta").read_text(encoding="utf-8")
        self.assertEqual(checked_in, render())
        self.assertEqual(checked_in.count("!(add-atom &self (wd_claim "), 8)
        self.assertIn("P1269 Q21198", checked_in)
        self.assertIn('revision "wd-Q224055"', checked_in)
        self.assertIn('"wp-es"', checked_in)


if __name__ == "__main__":
    unittest.main()
