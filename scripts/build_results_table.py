#!/usr/bin/env python3
"""Aggregate every committed evaluation_metrics.json into one summary table.

Reads results/llm/<condition>/<run>/evaluation_metrics.json and the Random
Forest CSVs under results/random_forest/, and writes
results/summary_metrics.csv (and prints it to stdout).
Stdlib only, so it runs anywhere:  python scripts/build_results_table.py
"""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "results" / "summary_metrics.csv"


def main() -> None:
    rows = []
    for cond in ("depression", "anxiety"):
        rf = ROOT / "results" / "random_forest" / cond / "evaluation_metrics.csv"
        if rf.exists():
            with rf.open(newline="") as f:
                last = list(csv.DictReader(f))[-1]
                rows.append({
                    "condition": cond, "method": "Random Forest", "run": "",
                    "model": "", "mae": float(last["test_mae_mean"]),
                    "rmse": float(last["test_rmse_mean"]), "r2": float(last["test_r2_mean"]),
                    "n_predictions": "",
                })
        for metrics in sorted((ROOT / "results" / "llm" / cond).glob("*/evaluation_metrics.json")):
            d = json.loads(metrics.read_text())
            o = d.get("overall", {})
            rows.append({
                "condition": cond,
                "method": "DTW-only" if "dtw-only" in metrics.parent.name else "DTW-RAG (LLM)",
                "run": metrics.parent.name, "model": d.get("model", ""),
                "mae": o.get("mae"), "rmse": o.get("rmse"), "r2": o.get("r2"),
                "n_predictions": o.get("n_predictions"),
            })
    rows.sort(key=lambda r: (r["condition"], r["mae"] if r["mae"] is not None else 9e9))
    OUT.parent.mkdir(parents=True, exist_ok=True)
    with OUT.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["condition", "method", "run", "model", "mae", "rmse", "r2", "n_predictions"])
        w.writeheader()
        w.writerows(rows)
    for r in rows:
        print(f"{r['condition']:11s} MAE={r['mae']:.4f} RMSE={r['rmse']:.4f} R2={r['r2']:.4f}  {r['method']}  {r['run'] or r['model']}")
    print(f"\nWrote {OUT.relative_to(ROOT)} ({len(rows)} rows)")


if __name__ == "__main__":
    main()
