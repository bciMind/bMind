#!/usr/bin/env python3
"""Compile the curated JSONL graph seed into a local MeTTa atomspace script."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SEEDS = ROOT / "seeds"
OUTPUT = ROOT / "poc" / "graph_seed.metta"
SAFE_ATOM = re.compile(r"^(?:[A-Za-z_][A-Za-z0-9_]*|[QP][0-9]+|[0-9]+)$")
REVISION = re.compile(r"(?:revisi[oó]n)\s+(\d+)", re.IGNORECASE)


def read_jsonl(path: Path) -> list[dict]:
    with path.open(encoding="utf-8") as handle:
        return [json.loads(line) for line in handle if line.strip()]


def atom(value: object) -> str:
    if isinstance(value, int):
        return str(value)
    if not isinstance(value, str):
        raise TypeError(f"Unsupported MeTTa atom value: {value!r}")
    if SAFE_ATOM.fullmatch(value):
        return value
    return json.dumps(value, ensure_ascii=False)


def render() -> str:
    graph = read_jsonl(SEEDS / "grafo.jsonl")
    sources = read_jsonl(SEEDS / "fuentes.jsonl")
    source_by_id = {row["id"]: row for row in sources}
    lines = [
        "; Generated from ../seeds/grafo.jsonl by export_graph_metta.py.",
        "; Local read-only query demo: no network or external actions.",
    ]

    for source_id, row in source_by_id.items():
        match = REVISION.search(row.get("title", ""))
        if match:
            lines.append(
                f"!(add-atom &self (revision {atom(source_id)} {match.group(1)}))"
            )

    for row in graph:
        kind = row["kind"]
        if kind == "wd_claim":
            fact = (
                "wd_claim", row["subject"], row["predicate"], row["object"],
                row["source"],
            )
        elif kind == "wd_sitelink":
            fact = (
                "wd_sitelink", row["subject"], row["predicate"], row["object"],
                row["source"],
            )
        elif kind == "wiki_link":
            fact = (
                "wiki_link", row["subject"], row["predicate"], row["object"],
                row["source"],
            )
        else:
            raise ValueError(f"Unknown graph record kind: {kind}")
        if row["source"] not in source_by_id:
            raise ValueError(f"Unknown source id: {row['source']}")
        lines.append("!(add-atom &self (" + " ".join(map(atom, fact)) + "))")
        if kind == "wd_claim":
            lines.append(
                "!(add-atom &self (reference_count "
                + " ".join(map(atom, (
                    row["subject"], row["predicate"], row["object"],
                    row["reference_count"], row["source"],
                )))
                + "))"
            )

    lines.extend([
        "",
        "; Query 1: retrieve the seeded relation and its source identifier.",
        "!(match &self (wd_claim $subject P1269 Q21198 $source) ($subject $source))",
        "; Query 2: retrieve the revision pinned by that source record.",
        '!(match &self (revision "wd-Q224055" $revision) $revision)',
        "; Query 3: retrieve editorial disambiguation links and their source.",
        '!(match &self (wiki_link "eswiki:Abstracción" links_to $target "wp-es") $target)',
        "",
    ])
    return "\n".join(lines)


def main() -> None:
    content = render()
    OUTPUT.write_text(content, encoding="utf-8")
    print(f"Escrito {OUTPUT.relative_to(ROOT)}")
    print(f"Registros del grafo: {len(read_jsonl(SEEDS / 'grafo.jsonl'))}")
    print("Consultas: claim P1269, revisión y enlaces editoriales")


if __name__ == "__main__":
    main()
