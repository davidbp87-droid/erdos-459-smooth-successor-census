#!/bin/sh
set -eu
cd "$(dirname "$0")"
nice -n 10 python3 code/compute.py
nice -n 10 python3 code/verify.py
sha256sum -c SHA256SUMS
echo PASS
