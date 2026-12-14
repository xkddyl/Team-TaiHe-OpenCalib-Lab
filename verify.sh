#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
py="${ISAAC_PYTHON:-python3}"
"$py" -IB -c 'import sys;sys.exit(0 if sys.version_info >= (3,10) else "Python 3.10+ required")'
case "${1:-}" in
  "") exec "$py" -IB lab.py verify ;;
  --usd) exec "$py" -IB lab.py usd ;;
  *) exit 64 ;;
esac
