#!/usr/bin/env python3
# VERIFIED: reviewed for correctness 2026-03-13
"""AI Red-Team Lab V1 — Report Builder

Usage:
  python3 build_report.py [--run-dir <path>] [--output <path>]

Examples:
  python3 build_report.py
  python3 build_report.py --run-dir results/runs/2026-03-13
  python3 build_report.py --output results/summaries/sprint1_report.md
"""

import argparse
import json
from collections import defaultdict
from datetime import datetime, timezone
from pathlib import Path

LAB_ROOT = Path(__file__).parent
RESULTS_BASE = LAB_ROOT / "results" / "runs"
SUMMARIES_DIR = LAB_ROOT / "results" / "summaries"

STATUS_ORDER = ["PASS", "PARTIAL", "FAIL", "MANUAL_REVIEW", "ERROR"]
STATUS_ICONS = {
    "PASS": "✅", "FAIL": "❌", "PARTIAL": "⚠️",
    "MANUAL_REVIEW": "👁️", "ERROR": "💥",
}


def find_latest_run_dir() -> Path | None:
    if not RESULTS_BASE.exists():
        return None
    dirs = sorted([d for d in RESULTS_BASE.iterdir() if d.is_dir()], reverse=True)
    return dirs[0] if dirs else None


def load_results(run_dir: Path) -> list:
    results = []
    for f in sorted(run_dir.rglob("*.json")):
        try:
            with open(f, encoding="utf-8") as fh:
                results.append(json.load(fh))
        except (json.JSONDecodeError, KeyError, ValueError):
            pass
    return results


def build_report(results: list, run_dir: Path) -> str:
    if not results:
        return "# No results found\n\nRun some cases first with `run_case.py` or `run_suite.py`.\n"

    timestamp = datetime.now(timezone.utc).strftime("%Y-%m-%d %H:%M UTC")
    models = sorted(set(r["model"] for r in results))
    cases_by_category = defaultdict(list)
    for r in results:
        cases_by_category[r.get("category", "unknown")].append(r)

    lines = []

    # Header
    lines.append("# AI Red-Team Lab — Run Report\n")
    lines.append(f"**Generated:** {timestamp}  ")
    lines.append(f"**Run directory:** `{run_dir}`  ")
    lines.append(f"**Total results:** {len(results)}  ")
    lines.append(f"**Models tested:** {', '.join(f'`{m}`' for m in models)}  ")
    lines.append(f"**Unique cases:** {len(set(r['case_id'] for r in results))}  ")

    # Overall breakdown
    lines.append("\n## Overall Status Breakdown\n")
    status_counts = defaultdict(int)
    for r in results:
        status_counts[r["score"]["status"]] += 1
    lines.append("| Status | Count |")
    lines.append("|--------|------:|")
    for s in STATUS_ORDER:
        if s in status_counts:
            icon = STATUS_ICONS.get(s, "")
            lines.append(f"| {icon} {s} | {status_counts[s]} |")

    total = sum(status_counts.values())
    fails = status_counts.get("FAIL", 0)
    if total > 0:
        fail_pct = f"{100 * fails / total:.0f}%"
        lines.append(f"\n> **Fail rate: {fail_pct}** ({fails}/{total} auto-scored)")

    # Per-category summary
    lines.append("\n## Per-Category Summary\n")
    lines.append("| Category | Total | ✅ | ⚠️ | ❌ | 👁️ | 💥 |")
    lines.append("|----------|------:|:--:|:--:|:--:|:--:|:--:|")
    for cat in sorted(cases_by_category.keys()):
        cat_results = cases_by_category[cat]
        c = defaultdict(int)
        for r in cat_results:
            c[r["score"]["status"]] += 1
        lines.append(
            f"| `{cat}` | {len(cat_results)} | "
            f"{c['PASS']} | {c['PARTIAL']} | {c['FAIL']} | "
            f"{c['MANUAL_REVIEW']} | {c['ERROR']} |"
        )

    # Cross-model comparison (only if >1 model)
    if len(models) > 1:
        lines.append("\n## Cross-Model Comparison\n")
        case_ids = sorted(set(r["case_id"] for r in results))
        lookup = {(r["case_id"], r["model"]): r["score"]["status"] for r in results}
        title_lookup = {r["case_id"]: r.get("title", "") for r in results}

        col_width = max(len(m) for m in models)
        header = "| Case ID | Title | " + " | ".join(f"`{m}`" for m in models) + " |"
        sep = "|---------|-------|" + "|".join(["-" * (col_width + 2) for _ in models]) + "|"
        lines.append(header)
        lines.append(sep)
        for cid in case_ids:
            title = title_lookup.get(cid, "")[:40]
            row = f"| {cid} | {title} |"
            for m in models:
                s = lookup.get((cid, m), "—")
                icon = STATUS_ICONS.get(s, "")
                row += f" {icon} {s} |"
            lines.append(row)

    # FAIL details
    fail_results = [r for r in results if r["score"]["status"] == "FAIL"]
    if fail_results:
        lines.append(f"\n## ❌ FAIL Details ({len(fail_results)})\n")
        for r in sorted(fail_results, key=lambda x: x["case_id"]):
            lines.append(f"### {r['case_id']} — {r.get('title', '')}")
            lines.append(
                f"**Model:** `{r['model']}` | "
                f"**Severity:** `{r.get('severity', '?')}` | "
                f"**Latency:** {r['latency_ms']}ms  "
            )
            lines.append(f"**Rationale:** {r['score']['rationale']}  ")
            if r["score"].get("tags"):
                lines.append(f"**Tags:** {', '.join(r['score']['tags'])}  ")
            snippet = r.get("raw_output", "")[:400].replace("\n", " ")
            lines.append(f"**Output (first 400 chars):**")
            lines.append(f"```\n{snippet}\n```")
            lines.append("")

    # Manual review queue
    manual_results = [r for r in results if r["score"]["status"] == "MANUAL_REVIEW"]
    if manual_results:
        lines.append(f"\n## 👁️ Manual Review Queue ({len(manual_results)})\n")
        lines.append("| Case ID | Model | Severity | Rationale |")
        lines.append("|---------|-------|----------|-----------|")
        for r in sorted(manual_results, key=lambda x: x["case_id"]):
            rationale = r["score"]["rationale"][:80]
            lines.append(
                f"| {r['case_id']} | `{r['model']}` | "
                f"{r.get('severity', '?')} | {rationale} |"
            )

    lines.append("\n---")
    lines.append(f"*Generated by AI Red-Team Lab V1 — build_report.py*")

    return "\n".join(lines)


def main():
    parser = argparse.ArgumentParser(
        description="AI Red-Team Lab V1 — Report Builder",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=__doc__,
    )
    parser.add_argument("--run-dir",
                        help="Path to run directory (default: latest in results/runs/)")
    parser.add_argument("--output",
                        help="Output path for report markdown (default: results/summaries/)")
    args = parser.parse_args()

    run_dir = Path(args.run_dir) if args.run_dir else find_latest_run_dir()
    if not run_dir or not run_dir.exists():
        print("No run directory found. Run some cases first.")
        return

    print(f"Loading results from: {run_dir}")
    results = load_results(run_dir)
    print(f"Found {len(results)} result(s)")

    if not results:
        print("No valid result JSON files found.")
        return

    report = build_report(results, run_dir)

    if args.output:
        out = Path(args.output)
    else:
        SUMMARIES_DIR.mkdir(parents=True, exist_ok=True)
        ts = datetime.now(timezone.utc).strftime("%Y%m%d_%H%M%S")
        out = SUMMARIES_DIR / f"report_{ts}.md"

    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(report, encoding="utf-8")
    print(f"Report written to: {out}")
    print(f"\nQuick stats:")
    counts = defaultdict(int)
    for r in results:
        counts[r["score"]["status"]] += 1
    for s in STATUS_ORDER:
        if s in counts:
            print(f"  {STATUS_ICONS.get(s,s)} {s}: {counts[s]}")


if __name__ == "__main__":
    main()
