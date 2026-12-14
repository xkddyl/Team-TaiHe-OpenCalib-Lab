#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
case "${1:-}" in ""|--usd) ;; *) exit 64;; esac
py="${ISAAC_PYTHON:-python3}"
"$py" -IB -c 'import sys;sys.exit(0 if sys.version_info >= (3,10) else "Python 3.10+ required")'
exec "$py" -IB tests/verify.py "$@"
