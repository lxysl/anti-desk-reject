# Hard Red Lines

## Universal Hard Red Lines

These issues are usually not about paper quality. They are about whether the submission can be sent to review at all. Fix them before submitting.

| Category | Red line | Minimum check |
|---|---|---|
| Reference authenticity | A cited work does not exist, or title/author/year/DOI/arXiv metadata do not match | Verify through at least two credible routes such as DOI, arXiv, Semantic Scholar, Crossref, or a field-specific index |
| Citation mapping | A manuscript cite key has no bibliography entry, or bibliography entries conflict with manuscript citations | Run the reference helper, compile LaTeX, and inspect unresolved citation warnings |
| Anonymization | Author, affiliation, acknowledgment, project page, repository owner, or PDF metadata reveals identity | Inspect PDF metadata, source files, supplementary materials, and linked landing pages |
| AI-use disclosure | The target venue or publisher requires AI-use disclosure but none is provided | Check the current official AI policy and state usage scope plus human responsibility |
| Hidden manipulation | Invisible text, prompt injection, or metadata instructions attempt to influence reviewers or LLM tools | Inspect PDF text layers, source comments, metadata, and supplementary files |
| Dual submission | The same archival work is under review elsewhere when prohibited | Confirm submission status with all authors |
| Ethics and compliance | Required human-subjects, privacy, sensitive-data, copyright, license, IRB, or consent materials are absent | Check the official ethics and responsible-AI requirements |
| Missing materials | Required checklist, statement, form, supplement, or cover letter is absent | Compare the package against the submission portal and author guide |

## AI Hallucination Checks

Focus on factual claims that look procedural or externally verifiable:

- "The official rules allow or require ..."
- "The dataset license permits ..."
- "The benchmark is publicly available ..."
- "A prior paper proposed, proved, or reported ..."
- "The journal or conference does not require an ethics statement ..."

These claims need support from an official policy, dataset page, paper text, license, or credible scholarly index. If no source can be located, rewrite the statement into a verifiable form or remove it.

## Reference Hallucination Checks

High-risk signals:

- The title looks plausible but cannot be found.
- The DOI resolves, but to a different article.
- The arXiv ID exists, but title/authors differ.
- Year, venue, volume, issue, or page fields are mutually inconsistent.
- The author list appears to mix authors from multiple real papers.
- The BibTeX entry is unusually complete but has no index hit.
- The reference appears only in an LLM output, informal webpage, or copied reference list.

Handling rules:

- No credible source found: mark `BLOCKED`.
- Source found but fields mismatch: mark `FIX` and rebuild BibTeX from the credible source.
- Only a preprint is found while the manuscript claims formal publication: mark `FIX` or `BLOCKED`, depending on whether the venue allows that citation status.
- Uncertain result: mark `UNKNOWN` and list the manual lookup paths still needed.
