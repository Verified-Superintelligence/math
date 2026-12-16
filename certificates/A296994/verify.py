"""Run both A296994 checks: the 100-point witness and the conditional fractional cover."""
import subprocess, sys
from pathlib import Path

here = Path(__file__).parent
for script in ("verify_lower.py", "verify_upper.py"):
    code = subprocess.run([sys.executable, "-I", str(here / script)]).returncode
    if code:
        sys.exit(code)
