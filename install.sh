#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
bash verify.sh
echo 'Offline resources ready. Desktop launch requires Isaac Sim 6.0.1 and RTX.'
