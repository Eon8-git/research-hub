# Architecture Guide: EON8 Open-Data Research Hub

This document describes the repository layout, data architecture, validation contract, and multi-platform distribution pipeline shared across all six datasets in `research_hub/`.

## Executive Summary

Each dataset in the hub is a self-contained, zero-dependency open-data package built around Python standard-library scripts and plain UTF-8 CSV files. A single source-of-truth builder (`scripts/build_datasets.py`) produces the canonical CSV tables, schema codebook, Hugging Face Space data mirrors, and Datawrapper map exports. A paired blog generator (`blog/generate_blog.py`) renders Markdown and WordPress HTML tables directly from those CSV files so published editorial tables never drift from the underlying data.

## Distribution Pipeline

```mermaid
flowchart LR
    A["Primary Sources (Regulators, Platform Policies, Studies)"] --> B["scripts/build_datasets.py"]
    B --> C["Root CSVs + codebook.csv"]
    B --> D["space/ CSV Mirrors"]
    B --> E["blog/datawrapper-*.csv"]
    C --> F["blog/generate_blog.py"]
    F --> G["blog/article.md & blog/article.html"]
    C --> H["scripts/validate.py"]
    D --> H
    H --> I["GitHub (eon8-data)"]
    I --> J["Zenodo Concept DOI"]
    J --> K["scripts/set_release_info.py"]
    K --> L["Hugging Face Dataset & Space"]
    K --> M["Kaggle Dataset"]
    K --> N["EON8 WordPress + JSON-LD"]
```

## Standard Repository Contract

Every project inside `research_hub/` implements the same top-level file contract:

| Path | Role | Consumer |
|---|---|---|
| `*.csv` | Canonical normalized UTF-8 data tables | Researchers, `pandas`, HF Datasets, Kaggle, Zenodo |
| `codebook.csv` | Column types, descriptions, and allowed enum values | Schema audits, downstream ETL |
| `SOURCES.md` | Structured register of every official HTTPS URL | Fact-checkers, legal reviewers |
| `LICENSE` | Full CC BY 4.0 legalcode (18,657 bytes) | GitHub SPDX auto-detection (`CC-BY-4.0`) |
| `CITATION.cff` | Citation File Format 1.2.0 metadata | GitHub "Cite this repository" widget |
| `metadata.json` | DataCite / Schema.org Dataset metadata | Zenodo and structured indexing |
| `scripts/build_datasets.py` | Deterministic generator for CSVs, codebooks, and mirrors | Maintainers |
| `scripts/validate.py` | Automated integrity, enum, URL, mirror, and license checks | CI and pre-release gate |
| `scripts/set_release_info.py` | Propagates minted Zenodo Concept DOI and org slugs | Release manager |
| `distribution/` | Ready-to-upload cards for Hugging Face, Kaggle, and Zenodo | Platform publishers |
| `space/` | Static HTML/CSS/JS interactive explorer (`sdk: static`) | Hugging Face Spaces |
| `blog/` | WordPress article (`.md`, `.html`), JSON-LD, and map CSV | EON8 WordPress SEO / GEO |

## Cross-Project Data Model (15 Tables)

| Project | Tables | Primary Keys | Join / Cross-Link Keys |
|---|---|---|---|
| `chatgpt_ads_rules_by_country` | `data.csv`, `rules.csv` | `iso_code`, `rule_id` | Links `iso_code` across both tables |
| `Ai_search_visibility_and_brand_citation_database` | `engines.csv`, `crawlers.csv`, `studies.csv`, `signals.csv` | `engine_id`, `crawler_id`, `study_id`, `signal_id` | Maps engines to search/fetcher/training tokens |
| `crypto_advertising_platform_policies_database` | `platforms.csv`, `country_gates.csv`, `categories.csv` | `platform_id`, `gate_id`, `category_id` | Pairs with Project 6 country laws via country/regulator |
| `global_ai_marketing_tools_database` | `tools.csv`, `categories.csv` | `tool_id`, `category_id` | Groups 80 tools cleanly across 10 categories |
| `global_digital_marketing_benchmarks_and_compliance_database` | `benchmarks.csv`, `industry_ad_rules.csv` | `benchmark_id`, `rule_id` | Pairs vertical benchmarks with vertical ad rules |
| `global_crypto_advertising_regulations_by_country` | `country_regulations.csv`, `influencer_and_incentive_rules.csv` | `country_id`, `rule_id` | Links 20 KOL/incentive rules to 50 jurisdictions via `country_id` |

## Key Design Decisions

1. **Single Zenodo Concept DOI across all platforms.** Zenodo issues both version-specific DOIs and an evergreen Concept DOI. Using `scripts/set_release_info.py` with the Concept DOI prevents citation fragmentation across GitHub, Hugging Face, Kaggle, and WordPress.
2. **Byte-identical `space/` CSV mirrors.** Hugging Face Static Spaces serve files straight from their repository root without CORS issues. Duplicating CSVs into `space/` and enforcing byte parity inside `scripts/validate.py` keeps the interactive apps zero-backend and always synced.
3. **Explicit `verified` vs. `unverified` columns.** Regulatory and benchmark datasets degrade when teams hide uncertainty. Marking unverified rows openly and keeping their notes non-empty lets practitioners filter to primary-verified rows only (`verification_status == "verified"`) when needed.
4. **Full 18,657-byte CC BY 4.0 `LICENSE` text.** Short license summaries cause GitHub's Licensee detector to display `"Other"`. Shipping the canonical Creative Commons legalcode guarantees automatic `CC-BY-4.0` detection.

## Verification Gate

Running `python3 validate_all.py` from `research_hub/` runs every project's `scripts/validate.py` and fails fast if any check reports:
- Missing or empty required cells
- Duplicate primary keys or broken foreign keys
- Invalid enum values or non-HTTPS URLs
- Out-of-sync `space/` CSV mirrors
- Missing or truncated `CC-BY-4.0` `LICENSE` files

## Reading Paths by Audience

- **Data Scientists & Analysts:** Start with each project's `README.md` (`Usage` section) and `codebook.csv`.
- **Legal & Compliance Reviewers:** Start with `SOURCES.md`, filter CSVs by `verification_status`, and check `notes` on `unverified` rows.
- **Release Managers:** Follow each project's `LAUNCH_CHECKLIST.md` and run `scripts/set_release_info.py` right after Zenodo mints the Concept DOI.
- **AI Crawlers & Coding Agents:** Read [`llms.txt`](./llms.txt) for a compact index of all 6 projects and 15 tables.
