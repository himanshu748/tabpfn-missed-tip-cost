"""Run the two taxi experiments from this repository, then evaluate the decision."""
import argparse
import subprocess
import sys
from pathlib import Path
import tempfile

parser = argparse.ArgumentParser(description=__doc__)
group = parser.add_mutually_exclusive_group()
group.add_argument("--quote", action="store_true")
group.add_argument("--live-cap", type=int, help="Per-call token estimate ceiling")
args = parser.parse_args()
root = Path("results")
if args.quote or args.live_cap is not None:
    if not args.quote and args.live_cap <= 0:
        parser.error("Specify a positive per-call quote cap")
    root = Path(tempfile.mkdtemp(prefix="taxi-", dir="."))
    print("New logs:", root, flush=True)
    for script in ["prepare_nyc_taxi", "prepare_first_week"]:
        subprocess.run([sys.executable, f"scripts/{script}.py"], check=True)
    for cohort, suffix, name, sizes in [
        ("week", "_week", "nyc-yellow-taxi-first-week-2024", ["400000"]),
        ("month", "", "nyc-yellow-taxi-2024-01", ["500000", "2000000"]),
    ]:
        flags = ["--estimate-only"] if args.quote else ["--max-estimated-tokens", str(args.live_cap)]
        subprocess.run([sys.executable, "scripts/run_scale_benchmark.py",
                        "--train-file", f"data/prepared/train{suffix}.parquet",
                        "--test-file", f"data/prepared/test{suffix}.parquet",
                        "--dataset-name", name, "--rows", "25000", "100000", *sizes,
                        "--out", str(root/f"scale_{cohort}.jsonl"), *flags], check=True)
if not args.quote:
    import json
    for cohort, expected in [("week", 3), ("month", 4)]:
        records = [json.loads(line) for line in (root/f"scale_{cohort}.jsonl").read_text().splitlines()]
        if len({r["train_rows"] for r in records if r["model"] == "tabpfn4" and r["status"] == "ok"}) != expected:
            sys.exit("Incomplete scale sweep. Decision withheld.")
    subprocess.run([sys.executable, "run.py", "--week", str(root/"scale_week.jsonl"),
                    "--month", str(root/"scale_month.jsonl"), *['--miss','2']], check=True)
