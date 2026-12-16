"""Check attainment of the determinants in DOI 10.5281/zenodo.25125745.

The checkers moved to certificates/A403325/ and certificates/A403326/. This script runs both.
"""
import runpy
from pathlib import Path

CERTIFICATES = Path(__file__).resolve().parents[1] / "certificates"

if __name__ == "__main__":
    for sequence in ("A403325", "A403326"):
        runpy.run_path(str(CERTIFICATES / sequence / "verify.py"))["check"]()
    print("Both values are attained. This check does not establish extremality.")
