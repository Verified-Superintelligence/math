#!/usr/bin/env python3
"""The combined checker was split by sequence into certificates/A350547/, A398429/ and A365621/.
This stub runs the three parts and prints their results in the original combined format."""
import json, subprocess, sys
from pathlib import Path

CERTIFICATES = Path(__file__).resolve().parents[1] / "certificates"
out = {}
for sequence in ("A350547", "A398429", "A365621"):
    run = subprocess.run([sys.executable, "-I", str(CERTIFICATES / sequence / "verify.py")],
                         stdout=subprocess.PIPE, text=True)
    if run.returncode:
        sys.exit(run.returncode)
    out.update(json.loads(run.stdout))
print(json.dumps(out, indent=1))
