#!/usr/bin/env python3
"""Run every certificates/A*/verify.py (Python 3.8+, standard library only).

Exit status 0 and a final line "ALL OK" if and only if every check passes.
Each checker starts in isolated mode so environment settings cannot disable assertions.
"""
import subprocess, sys
from pathlib import Path

failed = []
for script in sorted(Path(__file__).parent.glob("A*/verify.py")):
    print("==", script.parent.name, flush=True)
    if subprocess.run([sys.executable, "-I", str(script)]).returncode:
        failed.append(script.parent.name)
print("ALL OK" if not failed else "FAILED: " + ", ".join(failed))
sys.exit(1 if failed else 0)
