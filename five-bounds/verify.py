#!/usr/bin/env python3
"""Runs the three verification scripts on the six witness files (Python 3.8+, standard library only).
Exit status 0 and a final line "ALL OK" if and only if every check passes. Takes a few seconds."""
import os, subprocess, sys
here = os.path.dirname(os.path.abspath(__file__)); ok = True
for s in ("verify_a350547_a365621_a398429.py", "verify_a309370.py", "verify_a400437.py"):
    print("==", s, flush=True)
    ok &= subprocess.run([sys.executable, "-I", s], cwd=here).returncode == 0
print("ALL OK" if ok else "FAILED"); sys.exit(0 if ok else 1)
