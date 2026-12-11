#!/usr/bin/env python3
"""Run the full Flagship 1 verification suite (564 checks) in order.

Run: python3 src/run_checks.py
Prerequisites (raw CSVs, f1.db, Power BI model DB, previews) are
checked by each script: a missing file is a clean FAIL naming the
rebuild step, never a traceback.
"""
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = ["validate_headlines.py", "check_rfm.py",
           "check_order_status.py", "check_ltv_recheck.py",
           "check_nov2016_gap.py", "check_clean_trend.py",
           "check_powerbi_model.py", "check_dashboard_pages.py",
           "check_phase_e_publish.py", "check_architecture.py",
           "check_one_pager.py", "check_executive_summary.py",
           "check_phase_f_polish.py"]


def main():
    for step in SCRIPTS:
        print(f"== src/{step}")
        r = subprocess.run([sys.executable, str(ROOT / "src" / step)],
                           cwd=ROOT)
        if r.returncode != 0:
            print(f"FAIL: src/{step} exited {r.returncode}",
                  file=sys.stderr)
            raise SystemExit(r.returncode)
    print("Flagship 1 suite complete - 564 checks, all passed.")


if __name__ == "__main__":
    main()
