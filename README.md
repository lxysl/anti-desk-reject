# Anti Desk Reject

[中文](README_cn.md) | English

## Overview

`anti-desk-reject` is a Codex/Claude Code skill repository for pre-submission hard-gate audits of scholarly manuscripts. It focuses on issues that can cause a paper to be blocked, returned, or desk-rejected before review. It does not evaluate novelty, method quality, experimental strength, or scientific contribution.

The skill is designed for AI/ML conference, journal, and workshop submissions. It helps check:

- venue-specific hard requirements for formatting, page limits, anonymity, supplementary material, and AI-use disclosure;
- author-identifying leaks in double-blind submissions;
- citation and BibTeX consistency across title, authors, year, venue, DOI, and arXiv ID;
- fake references, unverifiable policy claims, and AI-hallucinated factual statements;
- missing ethics, limitations, data/code availability, conflict-of-interest, and submission-system declarations;
- PDF metadata, source files, supplementary materials, and repository links that may reveal private or author-identifying information.

## Repository Contents

- `SKILL.md`: the core skill instructions, including scope, workflow, output format, and desk-reject red lines.
- `references/hard-red-lines.md`: universal hard-risk checklist.
- `scripts/check_references.py`: a local reference-audit helper that extracts BibTeX entries, cited keys, missing entries, unused entries, DOI/arXiv signals, and lookup links.
- `agents/openai.yaml`: OpenAI/Codex agent display metadata.

## Installation

### Install in Codex

In Codex, simply say:

> Please help me install [lxysl/anti-desk-reject](https://github.com/lxysl/anti-desk-reject)

After installation, you can use it like this:

> Use anti-desk-reject to check whether my manuscript has hard desk-reject risks before submission to NeurIPS 2026 main conference.

### Install in Claude Code

In Claude Code, simply say:

> Please help me install [lxysl/anti-desk-reject](https://github.com/lxysl/anti-desk-reject)

After installation, you can use it like this:

> Use anti-desk-reject to check anonymity, reference, and AI-use disclosure risks before submission to ACL 2026 main conference.

## Reference-Check Helper

The helper uses only the Python standard library. It does not access the network and does not prove that a reference is real. Instead, it produces structured audit evidence and lookup routes for Crossref, Semantic Scholar, arXiv, deepxiv, or publisher pages.

```bash
python3 scripts/check_references.py --bib paper.bib --manuscript main.tex --out reference_audit.json
```

Typical output includes:

- number of BibTeX entries;
- number of cited keys in the manuscript;
- cited keys missing from `.bib`;
- `.bib` entries unused by the manuscript;
- entries missing title, author, or year fields;
- DOI, arXiv, and URL identifiers;
- Crossref, Semantic Scholar, arXiv, and deepxiv lookup links.

## Scope Boundaries

This skill does not judge whether a paper is “good enough.” It does not assess novelty, methodological soundness, experimental sufficiency, SOTA validity, or related-work completeness. It only checks hard compliance, completeness, and authenticity risks that should be fixed before submission.
