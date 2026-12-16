#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 A296994/check.py
python3 A296994/cover_check.py
python3 A228882/check.py
python3 A226220/check.py
python3 A399997/check.py
python3 A255981/check.py
python3 A271449/check.py
