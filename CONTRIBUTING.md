# Contributing to the EON8 Open-Data Research Hub

Thank you for helping keep these public datasets accurate. Every edit in this hub follows strict primary-source and reproducibility rules so researchers, compliance officers, and marketers can audit every row.

## Source and Verification Rules

1. **Primary sources only for `verified` status.** Set `verification_status` to `verified` only when you directly inspected an official statute, regulator notice, platform policy page, open web standard, or original empirical study.
2. **Keep `unverified` transparent.** If a jurisdiction or study relies on secondary reporting or an untranslated local-language decree, keep `verification_status` set to `unverified`, link the official regulator or publisher portal (`https://`), and state what remains to be audited in `notes`.
3. **Never fabricate metrics or copy external datasets verbatim.** Summarize rules and findings in original plain English. Cite published numbers only with the original publisher, year, and sample scope.
4. **Use `unclear` instead of guessing.** When a primary source is silent on a boolean or categorical field, code it as `unclear`.

## Editing Workflow

Do not hand-edit generated CSV files or blog HTML directly when a project ships a builder script. Edit the source generator so rebuilds never overwrite your change.

1. Fork the target project repository (or branch inside `research_hub/`).
2. Create a focused branch:
   ```bash
   git checkout -b fix/update-uk-fca-guidance
   ```
3. Update `scripts/build_datasets.py` (and `SOURCES.md` if adding a new official URL).
4. Rebuild CSVs, Space mirrors, and blog articles:
   ```bash
   python3 scripts/build_datasets.py
   python3 blog/generate_blog.py
   ```
5. Run the project validator and JavaScript syntax check:
   ```bash
   python3 scripts/validate.py
   node --check space/app.js
   ```
6. From the hub root, validate all six projects together:
   ```bash
   python3 validate_all.py
   ```
7. Update `CHANGELOG.md` under `[Unreleased]` following [Keep a Changelog](https://keepachangelog.com/).
8. Open a pull request including:
   - The exact official HTTPS URL supporting your change
   - The date you checked the source (`YYYY-MM-DD`)
   - Output from `python3 scripts/validate.py`

## Scope Guardrails

- **No paid placements:** Tool directories (`global_ai_marketing_tools_database`) accept verifiable product updates only. Affiliate rankings and sponsored listings are rejected.
- **No NFT datasets:** New crypto research additions exclude NFT-specific datasets and NFT promotional verticals.
- **No legal advice:** Keep disclaimers explicit that these datasets support research and compliance orientation rather than formal legal counsel.
