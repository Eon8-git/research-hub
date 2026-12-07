<a id="readme-top"></a>

[![Projects][projects-shield]][projects-url]
[![Records][records-shield]][records-url]
[![Verified][verified-shield]][verified-url]
[![License][license-shield]][license-url]
[![EON8][website-shield]][website-url]

<br />
<div align="center">
  <a href="https://www.eon8.com/">
    <img src="https://www.eon8.com/wp-content/uploads/2021/03/eon_logo-1.png" alt="EON8 Logo" width="210">
  </a>

  <h3 align="center">EON8 Open-Data Research Hub</h3>

  <p align="center">
    Six primary-sourced open datasets covering AI advertising law, AI search visibility, crypto ad platform policies, crypto statutory promotion rules, AI marketing tools, and empirical marketing benchmarks.
    <br />
    <a href="./ARCHITECTURE.md"><strong>Explore the architecture »</strong></a>
    <br />
    <br />
    <a href="#portfolio-catalog">Browse Datasets</a>
    &middot;
    <a href="./llms.txt">AI Index (llms.txt)</a>
    &middot;
    <a href="./CONTRIBUTING.md">Contributing Guide</a>
    &middot;
    <a href="https://www.eon8.com/">EON8 Website</a>
  </p>
</div>

<details>
  <summary>Table of Contents</summary>
  <ol>
    <li>
      <a href="#about-the-hub">About The Hub</a>
      <ul>
        <li><a href="#portfolio-catalog">Portfolio Catalog</a></li>
        <li><a href="#built-with">Built With</a></li>
      </ul>
    </li>
    <li>
      <a href="#getting-started">Getting Started</a>
      <ul>
        <li><a href="#prerequisites">Prerequisites</a></li>
        <li><a href="#local-validation">Local Validation</a></li>
      </ul>
    </li>
    <li><a href="#usage">Usage</a></li>
    <li><a href="#roadmap">Roadmap</a></li>
    <li><a href="#contributing">Contributing</a></li>
    <li><a href="#license">License</a></li>
    <li><a href="#contact">Contact</a></li>
    <li><a href="#acknowledgments">Acknowledgments</a></li>
  </ol>
</details>

## About The Hub

The **EON8 Open-Data Research Hub** houses six standalone, reproducible open datasets maintained by the **EON8 Research Team** (Research and Development, [EON8](https://www.eon8.com/)).

Every dataset follows the same publishing contract:

1. **Primary-sourced CSV tables** with strict schema definitions in `codebook.csv` and source registers in `SOURCES.md`.
2. **Honest verification tracking** separating directly confirmed primary sources (`verified`) from secondary or untranslated national decrees (`unverified`, always paired with official portal URLs and explicit notes).
3. **Full multi-platform distribution** ready for GitHub, Zenodo (Concept DOI), Hugging Face Datasets, Hugging Face Spaces (zero-backend lookup apps), Kaggle, and EON8 WordPress guides with 100% CSV-to-article parity.
4. **Automated quality gates** in each project's `scripts/validate.py` and the hub-wide [`validate_all.py`](./validate_all.py).

### Portfolio Catalog

| # | Project | Domain | Tables | Records | Cells | Verified |
|---|---|---|---|---:|---:|---:|
| 1 | [`chatgpt_ads_rules_by_country`](./chatgpt_ads_rules_by_country/README.md) | AI Advertising Compliance | `data.csv` (110), `rules.csv` (41) | 151 | 3,350 | 135 / 151 |
| 2 | [`Ai_search_visibility_and_brand_citation_database`](./Ai_search_visibility_and_brand_citation_database/README.md) | AI Search & GEO | `engines.csv` (15), `crawlers.csv` (28), `studies.csv` (18), `signals.csv` (32) | 93 | 1,549 | 69 / 93 |
| 3 | [`crypto_advertising_platform_policies_database`](./crypto_advertising_platform_policies_database/README.md) | Crypto Ad Platform Gates | `platforms.csv` (12), `country_gates.csv` (36), `categories.csv` (12) | 60 | 828 | 49 / 60 |
| 4 | [`global_ai_marketing_tools_database`](./global_ai_marketing_tools_database/README.md) | AI Marketing Ecosystem | `tools.csv` (80), `categories.csv` (10) | 90 | 1,360 | 90 / 90 |
| 5 | [`global_digital_marketing_benchmarks_and_compliance_database`](./global_digital_marketing_benchmarks_and_compliance_database/README.md) | Benchmarks & Vertical Law | `benchmarks.csv` (20), `industry_ad_rules.csv` (24) | 44 | 552 | 29 / 44 |
| 6 | [`global_crypto_advertising_regulations_by_country`](./global_crypto_advertising_regulations_by_country/README.md) | Crypto Statutory & KOL Law | `country_regulations.csv` (50), `influencer_and_incentive_rules.csv` (20) | 70 | 1,330 | 41 / 70 |
| **Total** | **6 Research Projects** | **AI, Digital Marketing & Crypto** | **15 CSV Tables** | **508** | **8,969** | **413 / 508** |

<p align="right">(<a href="#readme-top">back to top</a>)</p>

### Built With

* [![Python][Python-badge]][Python-url]
* [![JavaScript][JS-badge]][JS-url]
* [![Hugging Face][HF-badge]][HF-url]
* [![Zenodo][Zenodo-badge]][Zenodo-url]
* [![Kaggle][Kaggle-badge]][Kaggle-url]
* [![CC BY 4.0][CC-badge]][license-url]

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Getting Started

All datasets are plain UTF-8 CSV files with zero runtime dependencies. You only need Python 3.9+ to run builders and validators, and Node.js 18+ if you want to syntax-check the static Space apps.

### Clone this hub

Each dataset also lives in its own public GitHub repository. This hub tracks them as git submodules, so clone with:

```bash
git clone --recurse-submodules https://github.com/Eon8-git/research-hub.git
```

If you already cloned without submodules:

```bash
git submodule update --init --recursive
```

### Prerequisites

* Python 3.9 or higher (standard library only for all builders and validators)
* Optional: `pandas` or Hugging Face `datasets` for notebook analysis
* Optional: Node.js 18+ for `node --check space/app.js`

### Local Validation

Validate every schema, enum, HTTPS link, `codebook.csv`, Space mirror, and `CC-BY-4.0` license across all six projects in one command:

```bash
python3 validate_all.py
```

Preview any interactive lookup Space locally without a build step:

```bash
python3 -m http.server 8080 --directory global_crypto_advertising_regulations_by_country/space
```

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Usage

### Load Multiple Datasets Together in Python

Pair statutory country rules (Project 6) with ad platform gates (Project 3) to see where crypto campaigns face dual restrictions:

```python
import pandas as pd

country_law = pd.read_csv("global_crypto_advertising_regulations_by_country/country_regulations.csv")
kol_rules = pd.read_csv("global_crypto_advertising_regulations_by_country/influencer_and_incentive_rules.csv")
platform_gates = pd.read_csv("crypto_advertising_platform_policies_database/country_gates.csv")

# Countries with strict public ad bans or full crypto marketing prohibitions
strict_markets = country_law[
    country_law["crypto_ads_posture"].isin(["strict_public_ad_ban", "prohibited_all_crypto"])
]
print(strict_markets[["country_id", "country_name", "primary_regulator", "crypto_ads_posture"]])
```

### Propagate Zenodo Concept DOIs After Release

Inside any project directory, sync your minted Zenodo Concept DOI and platform handles across all distribution files in one step:

```bash
cd global_crypto_advertising_regulations_by_country
python3 scripts/set_release_info.py \
  --concept-doi "10.5281/zenodo.XXXXXXX" \
  --github-org "eon8-data" \
  --hf-org "EON8-Data" \
  --kaggle-user "eon8data"
```

See [ARCHITECTURE.md](./ARCHITECTURE.md) for the full cross-platform release pipeline and [llms.txt](./llms.txt) for machine-readable agent navigation.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Roadmap

- [x] Release v1.0 across 6 core open-data repositories (508 records, 8,969 cells)
- [x] Ship static interactive Hugging Face Spaces for all 6 datasets
- [x] Add hub-wide validation (`validate_all.py`), architecture guide (`ARCHITECTURE.md`), and `llms.txt`
- [ ] Publish v1.0 releases to GitHub (`eon8-data`), Zenodo, Hugging Face (`EON8-Data`), Kaggle (`eon8data`), and EON8 WordPress
- [ ] v1.1 (2027-Q1): Re-verify OpenAI ChatGPT Ads expansions, audit remaining `unverified` national legal rows against local-language gazettes, and track EU MiCA post-transition enforcement
- [ ] Expand portfolio with crypto KOL intelligence and crypto exchange marketing datasets (strictly excluding NFTs)

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Contributing

Corrections backed by official primary URLs (regulators, platform help centers, or peer-reviewed studies) are welcome. Read [CONTRIBUTING.md](./CONTRIBUTING.md) before opening a pull request.

1. Fork the target project repository.
2. Create a branch (`git checkout -b fix/update-regulator-source`).
3. Update `scripts/build_datasets.py` and rebuild (`python3 scripts/build_datasets.py && python3 blog/generate_blog.py`).
4. Run `python3 scripts/validate.py` and confirm zero errors.
5. Open a pull request citing the exact official HTTPS source URL.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## License

All datasets, codebooks, and documentation in the EON8 Research Hub are distributed under the **Creative Commons Attribution 4.0 International (`CC-BY-4.0`)** license. Each project contains the full canonical legalcode in its root `LICENSE` file.

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Contact

**EON8 Research Team** (Research and Development, [EON8](https://www.eon8.com/))

* Email: `sales@eonsofttech.in`
* Website: [https://www.eon8.com/](https://www.eon8.com/)
* Commercial Services: [ChatGPT Ads Agency](https://www.eon8.com/chatgpt-ads-agency/) &middot; [Cryptocurrency Marketing Agency](https://www.eon8.com/crptocurrency-marketing-agency/) &middot; [Crypto Influencer Marketing](https://www.eon8.com/crypto-influencer-marketing/) &middot; [AI Agent Development](https://www.eon8.com/ai-agent-development-services/)

<p align="right">(<a href="#readme-top">back to top</a>)</p>

## Acknowledgments

* Official financial, privacy, and advertising regulators linked across each project's `SOURCES.md`
* Open web standards bodies: IETF (RFC 9309), Schema.org, IndexNow, and `llmstxt.org`
* Empirical marketing research publishers: Baymard Institute, Pew Research Center, Princeton/Georgia Tech GEO authors, Ahrefs, Semrush, WordStream, Unbounce, Litmus, and HubSpot
* [Best-README-Template](https://github.com/othneildrew/Best-README-Template) and [Keep a Changelog](https://keepachangelog.com/) for documentation conventions

<p align="right">(<a href="#readme-top">back to top</a>)</p>

<!-- MARKDOWN LINKS & IMAGES -->
[projects-shield]: https://img.shields.io/badge/Projects-6_Open_Datasets-102044?style=for-the-badge
[projects-url]: #portfolio-catalog
[records-shield]: https://img.shields.io/badge/Records-508_(8,969_Cells)-174ce9?style=for-the-badge
[records-url]: #portfolio-catalog
[verified-shield]: https://img.shields.io/badge/Primary_Verified-413_%2F_508-13805c?style=for-the-badge
[verified-url]: ./ARCHITECTURE.md
[license-shield]: https://img.shields.io/badge/License-CC_BY_4.0-475569?style=for-the-badge
[license-url]: https://creativecommons.org/licenses/by/4.0/
[website-shield]: https://img.shields.io/badge/Publisher-EON8_Research-1543a4?style=for-the-badge
[website-url]: https://www.eon8.com/
[Python-badge]: https://img.shields.io/badge/Python_3.9+-3776AB?style=for-the-badge&logo=python&logoColor=white
[Python-url]: https://www.python.org/
[JS-badge]: https://img.shields.io/badge/Vanilla_JS-F7DF1E?style=for-the-badge&logo=javascript&logoColor=black
[JS-url]: https://developer.mozilla.org/en-US/docs/Web/JavaScript
[HF-badge]: https://img.shields.io/badge/Hugging_Face-FFD21E?style=for-the-badge&logo=huggingface&logoColor=black
[HF-url]: https://huggingface.co/EON8-Data
[Zenodo-badge]: https://img.shields.io/badge/Zenodo_DOI-024DAD?style=for-the-badge&logo=zenodo&logoColor=white
[Zenodo-url]: https://zenodo.org/
[Kaggle-badge]: https://img.shields.io/badge/Kaggle-20BEFF?style=for-the-badge&logo=kaggle&logoColor=white
[Kaggle-url]: https://www.kaggle.com/eon8data
[CC-badge]: https://img.shields.io/badge/CC_BY_4.0-EF9421?style=for-the-badge&logo=creativecommons&logoColor=white
