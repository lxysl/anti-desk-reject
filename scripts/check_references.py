#!/usr/bin/env python3
"""Extract BibTeX and citation signals for a desk-reject reference audit.

This helper intentionally uses only the Python standard library. It does not
prove that references exist; it prepares deterministic evidence and lookup
queries for Crossref, Semantic Scholar, arXiv, and deepxiv.
"""

from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from urllib.parse import quote_plus


ENTRY_START_RE = re.compile(r"@(?P<type>[A-Za-z]+)\s*\{\s*(?P<key>[^,\s]+)\s*,")
FIELD_RE = re.compile(r"(?P<name>[A-Za-z][A-Za-z0-9_-]*)\s*=\s*(?P<value>.+)", re.DOTALL)
CITE_COMMAND_RE = re.compile(
    r"\\(?:cite|citet|citep|citealp|citeauthor|citeyear|parencite|textcite|autocite)"
    r"(?:\s*\[[^\]]*\]){0,2}\s*\{([^{}]+)\}"
)
PANDOC_CITE_RE = re.compile(r"@([A-Za-z0-9_:\-./]+)")
ARXIV_RE = re.compile(r"(?:arXiv:)?(?P<id>\d{4}\.\d{4,5}(?:v\d+)?)", re.IGNORECASE)


def strip_wrappers(value: str) -> str:
    value = value.strip().rstrip(",").strip()
    changed = True
    while changed and len(value) >= 2:
        changed = False
        if value[0] == "{" and value[-1] == "}":
            value = value[1:-1].strip()
            changed = True
        if value[0] == '"' and value[-1] == '"':
            value = value[1:-1].strip()
            changed = True
    return value


def normalize_latex_text(value: str) -> str:
    value = strip_wrappers(value)
    value = re.sub(r"\\[A-Za-z]+\*?(?:\[[^\]]*\])?(?:\{([^{}]*)\})?", r"\1", value)
    value = value.replace("{", "").replace("}", "")
    value = re.sub(r"\s+", " ", value)
    return value.strip()


def split_fields(body: str) -> list[str]:
    fields: list[str] = []
    start = 0
    brace_depth = 0
    quote_open = False
    for index, char in enumerate(body):
        if char == '"' and (index == 0 or body[index - 1] != "\\"):
            quote_open = not quote_open
        elif not quote_open:
            if char == "{":
                brace_depth += 1
            elif char == "}":
                brace_depth = max(0, brace_depth - 1)
            elif char == "," and brace_depth == 0:
                part = body[start:index].strip()
                if part:
                    fields.append(part)
                start = index + 1
    tail = body[start:].strip()
    if tail:
        fields.append(tail)
    return fields


def find_entry_end(text: str, start: int) -> int:
    brace_depth = 0
    in_quote = False
    saw_open = False
    for index in range(start, len(text)):
        char = text[index]
        if char == '"' and (index == 0 or text[index - 1] != "\\"):
            in_quote = not in_quote
        if in_quote:
            continue
        if char == "{":
            brace_depth += 1
            saw_open = True
        elif char == "}":
            brace_depth -= 1
            if saw_open and brace_depth == 0:
                return index + 1
    return len(text)


def parse_bibtex(text: str) -> list[dict[str, object]]:
    entries: list[dict[str, object]] = []
    cursor = 0
    while True:
        match = ENTRY_START_RE.search(text, cursor)
        if match is None:
            break
        end = find_entry_end(text, match.start())
        raw_entry = text[match.start():end]
        body_start = match.end()
        body = text[body_start:end - 1]
        fields: dict[str, str] = {}
        for part in split_fields(body):
            field_match = FIELD_RE.match(part)
            if field_match is not None:
                name = field_match.group("name").lower()
                fields[name] = normalize_latex_text(field_match.group("value"))
        entries.append(
            {
                "key": match.group("key"),
                "type": match.group("type").lower(),
                "fields": fields,
                "raw": raw_entry,
            }
        )
        cursor = end
    return entries


def extract_citations(text: str) -> set[str]:
    keys: set[str] = set()
    for match in CITE_COMMAND_RE.finditer(text):
        for key in match.group(1).split(","):
            clean_key = key.strip()
            if clean_key:
                keys.add(clean_key)
    for match in PANDOC_CITE_RE.finditer(text):
        keys.add(match.group(1))
    return keys


def first_author(author_field: str) -> str:
    first = author_field.split(" and ")[0].strip()
    if "," in first:
        return first.split(",", 1)[0].strip()
    parts = first.split()
    return parts[-1] if parts else ""


def find_arxiv_id(fields: dict[str, str]) -> str:
    candidates = [
        fields.get("eprint", ""),
        fields.get("archiveprefix", ""),
        fields.get("doi", ""),
        fields.get("url", ""),
        fields.get("note", ""),
    ]
    joined = " ".join(candidates)
    match = ARXIV_RE.search(joined)
    return match.group("id") if match is not None else ""


def build_lookup(entry: dict[str, object]) -> dict[str, str]:
    fields = entry["fields"]
    assert isinstance(fields, dict)
    title = str(fields.get("title", ""))
    author = str(fields.get("author", ""))
    year = str(fields.get("year", ""))
    doi = str(fields.get("doi", "")).replace("https://doi.org/", "").strip()
    arxiv_id = find_arxiv_id(fields)
    query_parts = [part for part in [title, first_author(author), year] if part]
    query = " ".join(query_parts) or str(entry["key"])
    lookup = {
        "semantic_scholar": (
            "https://api.semanticscholar.org/graph/v1/paper/search?"
            f"query={quote_plus(query)}&limit=5&fields=title,year,authors,venue,externalIds,url,publicationTypes"
        ),
        "semantic_scholar_web": f"https://www.semanticscholar.org/search?q={quote_plus(query)}&sort=relevance",
        "crossref": f"https://api.crossref.org/works?rows=5&query.title={quote_plus(title or query)}",
        "google_scholar_query": query,
    }
    if doi:
        lookup["doi"] = f"https://doi.org/{doi}"
        lookup["crossref_doi"] = f"https://api.crossref.org/works/{quote_plus(doi)}"
    if arxiv_id:
        lookup["arxiv"] = f"https://arxiv.org/abs/{arxiv_id}"
        lookup["deepxiv"] = f"deepxiv paper {arxiv_id} --brief"
    else:
        lookup["deepxiv_search"] = f"deepxiv search \"{title or query}\" --limit 5"
    return lookup


def audit_entries(entries: list[dict[str, object]], cited_keys: set[str]) -> dict[str, object]:
    bib_keys = {str(entry["key"]) for entry in entries}
    missing_bib_entries = sorted(cited_keys - bib_keys)
    unused_bib_entries = sorted(bib_keys - cited_keys) if cited_keys else []
    duplicate_keys = sorted({key for key in bib_keys if sum(str(entry["key"]) == key for entry in entries) > 1})
    audited_entries = []
    for entry in entries:
        fields = entry["fields"]
        assert isinstance(fields, dict)
        required_missing = [
            name
            for name in ["title", "author", "year"]
            if not str(fields.get(name, "")).strip()
        ]
        identifiers = {
            "doi": str(fields.get("doi", "")).strip(),
            "arxiv_id": find_arxiv_id(fields),
            "url": str(fields.get("url", "")).strip(),
        }
        risk_flags = []
        if required_missing:
            risk_flags.append("missing_required_metadata")
        if not any(identifiers.values()):
            risk_flags.append("no_doi_arxiv_or_url")
        audited_entries.append(
            {
                "key": entry["key"],
                "type": entry["type"],
                "title": fields.get("title", ""),
                "author": fields.get("author", ""),
                "year": fields.get("year", ""),
                "venue": fields.get("booktitle", fields.get("journal", "")),
                "identifiers": identifiers,
                "risk_flags": risk_flags,
                "lookup": build_lookup(entry),
            }
        )
    return {
        "summary": {
            "bib_entries": len(entries),
            "cited_keys": len(cited_keys),
            "missing_bib_entries": len(missing_bib_entries),
            "unused_bib_entries": len(unused_bib_entries),
            "duplicate_keys": len(duplicate_keys),
        },
        "missing_bib_entries": missing_bib_entries,
        "unused_bib_entries": unused_bib_entries,
        "duplicate_keys": duplicate_keys,
        "entries": audited_entries,
    }


def read_text(path: Path) -> str:
    return path.read_text(encoding="utf-8")


def main() -> None:
    parser = argparse.ArgumentParser(description="Prepare a BibTeX citation hallucination audit.")
    parser.add_argument("--bib", nargs="+", required=True, help="BibTeX file(s) to inspect.")
    parser.add_argument("--manuscript", nargs="*", default=[], help="Manuscript source file(s) to scan for citations.")
    parser.add_argument("--out", help="Optional JSON output path.")
    args = parser.parse_args()

    entries: list[dict[str, object]] = []
    for bib_path_raw in args.bib:
        bib_path = Path(bib_path_raw)
        entries.extend(parse_bibtex(read_text(bib_path)))

    cited_keys: set[str] = set()
    for manuscript_path_raw in args.manuscript:
        manuscript_path = Path(manuscript_path_raw)
        cited_keys.update(extract_citations(read_text(manuscript_path)))

    result = audit_entries(entries, cited_keys)
    output = json.dumps(result, ensure_ascii=False, indent=2)
    if args.out:
        Path(args.out).write_text(output + "\n", encoding="utf-8")
    else:
        print(output)


if __name__ == "__main__":
    main()
