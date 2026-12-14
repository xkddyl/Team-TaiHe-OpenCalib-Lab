#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
case "${1:-}" in
  --offline) mode=offline ;;
  "") mode=launch ;;
  *) exit 64 ;;
esac
exec "${ISAAC_PYTHON:-python3}" -IB lab.py "$mode"
