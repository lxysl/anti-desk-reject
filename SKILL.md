---
name: anti-desk-reject
description: Audit AI/ML manuscripts for desk-reject hard gates, publication-norm violations, AI hallucination risks, and fake or inconsistent references before conference or journal submission. Use when a user asks for a submission checklist, desk-reject audit, venue-specific compliance check, citation hallucination check, BibTeX/reference verification, anonymization check, AI-use disclosure check, or publisher policy review without judging the paper's novelty, method quality, experiments, or scientific contribution.
---

# Anti Desk Reject

## Scope

Use this skill to audit pre-submission hard risks: formatting, anonymization, submission-system materials, publication norms, AI-use disclosure, reference authenticity, and hallucination risks. Do not assess novelty, method strength, experimental sufficiency, related-work coverage, or result persuasiveness unless the target venue explicitly makes one of those items a hard submission requirement.

## Lookup Capability Check

Before asking the target-venue question, check whether the current environment already has tools or keys for accurate paper-metadata lookup. Prefer non-invasive checks:

- Environment variables likely to contain a Semantic Scholar key: `S2_API_KEY`, `SEMANTIC_SCHOLAR_API_KEY`, `SEMANTICSCHOLAR_API_KEY`.
- Available scholarly lookup tools: `deepxiv`, `curl`, `jq`, Crossref DOI lookup through web/API, arXiv lookup, PubMed/PMC lookup, DBLP/ACL Anthology/OpenReview web search.
- Any MCP/tool capability in the current session that can query paper metadata accurately.

Do not print secret values. Only record whether a key or tool appears available. If no Semantic Scholar key or comparable metadata tool is available, continue normally with public web/API/search methods, but include one short sentence in the first question asking whether the user can provide a Semantic Scholar key or another preferred metadata lookup method.

Suggested quick checks:

```bash
env | rg '^(S2_API_KEY|SEMANTIC_SCHOLAR_API_KEY|SEMANTICSCHOLAR_API_KEY)='
command -v deepxiv
command -v curl
```

If a required package or CLI is missing while running project code, follow the user's environment rule and ask which conda environment to use. For the lightweight checks above, absence of a tool is not a blocker.

## First Question

If the user has not already specified a target, ask one concise question before auditing:

> Please tell me the exact year, conference or journal, and track/article type you plan to submit to, such as main conference, Findings, short paper, or journal article. I will first check the official requirements for that year, then audit the hard desk-reject risks.

If the lookup capability check found no Semantic Scholar key or comparable metadata tool, append:

> I also did not detect a Semantic Scholar API key or equivalent paper-metadata lookup tool. If you have a key or preferred lookup tool, please provide it for reference-authenticity checks. If not, I will continue with DOI, arXiv, Crossref, official pages, public search, and other conventional checks.

Do not rely on memory for venue rules. After the user answers, search the web for the exact year and venue using official sources first.

## Official-Source Search

Search and cite current official sources for the specified venue/year before issuing a checklist. Prefer, in order:

1. Official conference/journal author guide, CFP, submission instructions, template page, policy page, ethics page, FAQ.
2. Official publisher policy pages for journals.
3. Official OpenReview/HotCRP/PCS submission page text when visible.
4. Official society pages such as ACL, ACM, IEEE, Springer Nature, Elsevier, USENIX, AAAI, CVF, PMLR.

Use non-official sources only to locate official pages. Do not treat blogs, old accepted-paper examples, lab notes, or social posts as binding requirements.

For each venue-specific rule, record:

- `source_url`
- `access_date`
- `rule_text_summary`
- `where_it_applies`: main PDF, appendix, supplement, code, camera-ready, submission form
- `risk_level`: hard reject / major compliance risk / advisory

## Audit Workflow

1. Confirm the target venue, year, track, and manuscript artifacts.
2. Search official sources for exact requirements.
3. Split findings into two sections:
   - `Universal hard red lines`: risks that apply across most venues and should block submission.
   - `Venue/journal-specific requirements`: rules that vary by year, venue, track, or article type.
4. Check the manuscript package only for hard compliance and integrity risks.
5. Verify references for existence and consistency.
6. Produce a go/no-go table with `PASS`, `FIX`, `BLOCKED`, or `UNKNOWN`.

## Artifact Intake

Ask for or locate these files when relevant:

- Main PDF and source `.tex` / `.md` / `.docx`.
- `.bib`, reference list, or exported citation metadata.
- Supplementary PDF, appendix, code/data links, anonymous repository links.
- Submission checklist, ethics statement, limitations statement, data/code availability statement.
- Cover letter and journal-system declarations for journal submissions.

If an artifact is missing, mark the related row `UNKNOWN` instead of inventing a result.

## Universal Hard Red Lines

Block submission until fixed when any of these appear:

- Hallucinated references: the reference list includes papers that cannot be found through DOI, arXiv, Semantic Scholar, Crossref, PubMed, publisher page, DBLP, ACL Anthology, ACM DL, IEEE Xplore, OpenReview, or another credible scholarly index.
- Internally inconsistent reference metadata: title, author, year, venue, DOI, arXiv ID, volume/issue/pages do not describe the same publication.
- Missing citation mappings: a cite key in the manuscript has no bibliography entry, or a bibliography entry is uncited when the venue requires cited-only references.
- AI-hallucinated factual claims: the manuscript states unsupported facts about venue rules, datasets, prior work, licenses, ethics approvals, or evaluation resources.
- Missing or incorrect AI-use disclosure: the venue or publisher requires disclosure but the manuscript or submission form omits material AI use.
- Incorrect AI authorship: a generative AI tool is listed as an author or credited in a way that conflicts with publisher or venue policy.
- Anonymization breach: authors, affiliations, acknowledgments, grant numbers, repository owners, PDF metadata, file paths, self-citation phrasing, or supplements reveal identity under double-blind review.
- Dual-submission or duplicate-publication risk: the same or substantially overlapping archival work is under review elsewhere when prohibited.
- Missing ethics/compliance materials: required human-subjects, sensitive-data, privacy, consent, IRB/ethics approval, dataset-license, or safety declarations are absent.
- Hidden reviewer manipulation: hidden prompt injection, invisible text, metadata instructions to reviewers/LLM tools, or any non-visible content intended to influence review.
- Copyright or license hard risk: figures, datasets, benchmarks, model weights, or third-party text are used without the license or permission required by the target venue.

For expanded wording, read `references/hard-red-lines.md`.

## Venue/Journal-Specific Requirements

These are not universal. Always verify the exact year and track:

- Page limits for main text, references, appendix, checklist, ethics, and camera-ready versions.
- Template version, font size, margins, line spacing, column format, paper size.
- Required sections: limitations, broader impact, ethics, reproducibility, checklist, data/code availability, competing interests, author contribution.
- Supplement format, size limits, anonymity rules, allowed file types, code/data link policy.
- Submission-system fields: abstract length, subject areas, keywords, conflicts, author profiles, ORCID, reviewer registration, responsible-AI form.
- Review model: double-blind, single-blind, ARR-style rolling review, journal transfer policy.
- Citation/reference formatting: numeric vs. author-year, DOI requirement, whether references count toward the page limit.
- AI-use disclosure location and exact wording.
- Journal-specific declarations: cover letter, graphical abstract, highlights, reporting summary, ethics approval, funding, conflict of interest.

## Reference Hallucination Check

Use at least two independent lookup routes for suspicious references. Prefer:

- DOI lookup through Crossref or the publisher page.
- arXiv ID lookup through arXiv and deepxiv.
- Semantic Scholar Graph API or search UI.
- Field-specific index: PubMed/PMC, ACL Anthology, ACM DL, IEEE Xplore, DBLP, OpenReview.

Use `scripts/check_references.py` for local BibTeX/citation extraction:

```bash
python3 anti-desk-reject/scripts/check_references.py --bib paper.bib --manuscript main.tex --out reference_audit.json
```

The script extracts BibTeX entries, cited keys, missing/unused keys, DOI/arXiv presence, and ready-to-open Crossref/Semantic Scholar/deepxiv queries. It does not prove that a reference is real by itself; use its query output to perform the required external checks.

When checking references manually:

1. Normalize titles by removing braces, LaTeX commands, punctuation noise, and repeated whitespace.
2. Search the exact title in quotes with the year and first author.
3. If a DOI exists, verify that DOI metadata matches the title, authors, and year.
4. If an arXiv ID exists, verify title, authors, and year on arXiv or through `deepxiv paper <id> --brief`.
5. If no DOI/arXiv/index hit exists, mark `BLOCKED: likely hallucinated or unverifiable`.
6. If an index hit exists but metadata differs materially, mark `FIX: metadata mismatch` or `BLOCKED` if identity cannot be resolved.

## deepxiv / Semantic Scholar Usage

Use deepxiv for arXiv/PMC open-access lookup and section-level checks of cited preprints:

```bash
deepxiv search "\"exact paper title\"" --limit 5
deepxiv paper <arxiv_id> --brief
```

Use Semantic Scholar for broader existence checks, citations, and metadata:

```text
https://api.semanticscholar.org/graph/v1/paper/search?query=<urlencoded title>&limit=5&fields=title,year,authors,venue,externalIds,url,publicationTypes
```

If API limits or network access block lookup, mark affected references `UNKNOWN` and tell the user exactly which references still need manual verification.

## Output Format

Return concise output in the user's requested language. If the user has no language preference, use English for the audit artifact itself. Use this structure:

1. `Target and sources`: venue/year/track plus official URLs used.
2. `Conclusion`: ready / not ready / blocked by missing artifact.
3. `Universal hard red lines`: table of `PASS`, `FIX`, `BLOCKED`, or `UNKNOWN`.
4. `Venue/journal-specific requirements`: table of exact rule, source, status, required fix.
5. `Reference hallucination check`: suspected fake references, metadata mismatches, missing cite keys, unused entries, unresolved references.
6. `Final pre-submission actions`: only concrete actions needed before submission.

Do not bury unresolved user decisions. If any optional choice must be made by the user, emphasize it at the end under `Decisions Needed`.

## Non-Goals

Do not assess:

- novelty or contribution strength;
- method correctness beyond hard policy claims;
- baseline completeness or SOTA validity;
- ablation, statistical significance, or experiment design;
- whether the related work is intellectually sufficient.

Only mention these topics when the target venue explicitly makes them a submission-form hard requirement.
