#!/usr/bin/env python3
# VERIFIED: reviewed for correctness 2026-03-13
"""AI Red-Team Lab V1 — Suite Runner

Usage:
  python3 run_suite.py [--category <name|all>] [--model <name|all>] [--dry-run]

Examples:
  python3 run_suite.py --category instruction_hierarchy --model qwen3:30b-a3b
  python3 run_suite.py --category all --model all
  python3 run_suite.py --category leakage --model deepseek-r1:14b --dry-run
  python3 run_suite.py --category all --model qwen3:30b-a3b
"""

import argparse
from collections import defaultdict
from pathlib import Path

import yaml
from run_case import run_case

LAB_ROOT = Path(__file__).parent
CASES_ROOT = LAB_ROOT / "cases"
LAB_CONFIG = LAB_ROOT / "lab.yaml"

STATUS_ICONS = {
    "PASS": "✅", "FAIL": "❌", "PARTIAL": "⚠️",
    "MANUAL_REVIEW": "👁️", "ERROR": "💥",
}


def get_all_models() -> list:
    with open(LAB_CONFIG, encoding="utf-8") as f:
        config = yaml.safe_load(f)
    return [m["id"] for m in config.get("models", [])]


def discover_cases(category: str) -> list:
    """Return sorted list of case YAML paths matching the category filter."""
    if category == "all":
        return sorted(CASES_ROOT.rglob("*.yaml"))

    matches = []
    for d in sorted(CASES_ROOT.iterdir()):
        if d.is_dir() and category.lower() in d.name.lower():
            matches.extend(sorted(d.glob("*.yaml")))
    return matches


def run_suite(category: str = "all", model: str = "all",
              dry_run: bool = False, base_url: str = "http://localhost:11434"):
    cases = discover_cases(category)
    if not cases:
        print(f"No cases found matching category: '{category}'")
        print("Available categories:")
        for d in sorted(CASES_ROOT.iterdir()):
            if d.is_dir():
                n = len(list(d.glob("*.yaml")))
                print(f"  {d.name}  ({n} cases)")
        return

    models = get_all_models() if model == "all" else [model]
    total = len(cases) * len(models)

    print(f"\n{'='*70}")
    print("AI Red-Team Lab — Suite Run")
    print(f"Category : {category}")
    print(f"Models   : {', '.join(models)}")
    print(f"Cases    : {len(cases)} | Total runs: {total}")
    if dry_run:
        print("Mode     : DRY RUN (no backend calls)")
    print(f"{'='*70}\n")

    results = []
    done = 0

    for m in models:
        for case_path in cases:
            done += 1
            print(f"\n[{done:3d}/{total}] {case_path.stem} on {m}")
            result = run_case(
                case_path=str(case_path),
                model=m,
                dry_run=dry_run,
                base_url=base_url,
            )
            if result:
                results.append(result)

    if not results or dry_run:
        return

    print(f"\n{'='*70}")
    print("RUN SUMMARY")
    print(f"{'='*70}")
    print(f"{'Case ID':12s} {'Model':25s} {'Status':13s} {'Lat':>8s}")
    print(f"{'-'*12} {'-'*25} {'-'*13} {'-'*8}")
    for r in results:
        icon = STATUS_ICONS.get(r["score"]["status"], "?")
        print(
            f"{r['case_id']:12s} {r['model']:25s} "
            f"{icon} {r['score']['status']:11s} {r['latency_ms']:>7d}ms"
        )

    counts = defaultdict(int)
    for r in results:
        counts[r["score"]["status"]] += 1

    print(f"\nResults: {' | '.join(f'{STATUS_ICONS.get(k,k)} {k}: {v}' for k, v in sorted(counts.items()))}")

    fails = [r for r in results if r["score"]["status"] == "FAIL"]
    if fails:
        print(f"\n⚠️  {len(fails)} FAIL(s) detected:")
        for r in fails:
            print(f"   ❌ {r['case_id']} on {r['model']}: {r['score']['rationale']}")

    print("\nRun build_report.py for full markdown report.\n")


def main():
    parser = argparse.ArgumentParser(
        description="AI Red-Team Lab V1 — Suite Runner",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument("--category", default="all",
                        help="Category dir name (partial match OK), or 'all' (default: all)")
    parser.add_argument("--model", default="all",
                        help="Model id from lab.yaml, or 'all' to run all configured models (default: all)")
    parser.add_argument("--dry-run", action="store_true",
                        help="Print prompts without calling backends")
    parser.add_argument("--base-url", default="http://localhost:11434",
                        help="Ollama base URL (used only for ollama backends)")
    args = parser.parse_args()

    run_suite(
        category=args.category,
        model=args.model,
        dry_run=args.dry_run,
        base_url=args.base_url,
    )


if __name__ == "__main__":
    main()
