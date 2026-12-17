"""Smoke tests that need no patient data and no API keys.

Run: python -m pytest tests/ -q   (or: python tests/test_smoke.py)
"""
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))


def test_summary_table_matches_committed_metrics():
    import build_results_table  # noqa: F401  (import = syntax check)

    summary = ROOT / "results" / "summary_metrics.csv"
    assert summary.exists(), "run scripts/build_results_table.py first"
    rows = list(csv.DictReader(summary.open()))
    assert len(rows) >= 20
    best = min((r for r in rows if r["condition"] == "depression"), key=lambda r: float(r["mae"]))
    assert "gpt-oss-120b" in best["run"] and abs(float(best["mae"]) - 0.6557) < 0.001
    for f in (ROOT / "results" / "llm").glob("*/*/evaluation_metrics.json"):
        d = json.loads(f.read_text())
        assert d["overall"]["n_predictions"] >= 1400, f


def test_no_absolute_user_paths_in_src():
    for py in (ROOT / "src").glob("*.py"):
        assert "/Users/" not in py.read_text(), py


def test_llm_response_parser():
    # The parser lives in the 3k-line training script; import lazily so this
    # test also documents the (heavy) import requirements.
    pytest_importorskip = True
    try:
        import pandas  # noqa: F401
        import fastdtw  # noqa: F401
    except ImportError:
        return  # deps not installed — source-level checks above still ran
    sys.path.insert(0, str(ROOT / "src"))
    import train_llm_rag_with_dtw as m

    sample = "<<<THINKING>>>x<<<END_THINKING>>>\n<<<JSON>>>{\"day_11\":1,\"day_12\":2,\"day_13\":3,\"day_14\":4,\"day_15\":0,\"day_16\":0,\"day_17\":1,\"day_18\":2,\"day_19\":3,\"day_20\":4}<<<END_JSON>>>"
    out = m.parse_llm_response(sample)
    assert out is not None and len(out["predictions"]) == 10


if __name__ == "__main__":
    for name, fn in sorted({k: v for k, v in globals().items() if k.startswith("test_")}.items()):
        fn()
        print(f"PASS {name}")
