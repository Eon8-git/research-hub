#!/usr/bin/env python3
"""Runs scripts/validate.py across all EON8 Research Hub projects."""

import os
import subprocess
import sys

HUB_ROOT = os.path.dirname(os.path.abspath(__file__))

PROJECTS = [
    "chatgpt_ads_rules_by_country",
    "Ai_search_visibility_and_brand_citation_database",
    "crypto_advertising_platform_policies_database",
    "global_ai_marketing_tools_database",
    "global_digital_marketing_benchmarks_and_compliance_database",
    "global_crypto_advertising_regulations_by_country",
]


def main():
    failed = []
    for name in PROJECTS:
        proj_dir = os.path.join(HUB_ROOT, name)
        validator = os.path.join(proj_dir, "scripts", "validate.py")
        print(f"=== Validating {name} ===")
        if not os.path.exists(validator):
            print(f"[ERROR] Missing validator: {validator}", file=sys.stderr)
            failed.append(name)
            continue
        res = subprocess.run([sys.executable, validator], cwd=proj_dir)
        if res.returncode != 0:
            failed.append(name)
        print()

    if failed:
        print(f"FAILED ({len(failed)}/{len(PROJECTS)}): {', '.join(failed)}", file=sys.stderr)
        sys.exit(1)
    print(f"ALL {len(PROJECTS)}/{len(PROJECTS)} EON8 RESEARCH HUB PROJECTS PASSED VALIDATION.")


if __name__ == "__main__":
    main()
