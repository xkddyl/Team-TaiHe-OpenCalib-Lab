#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
bash verify.sh
echo 'Room shell and offline exercise ready. Original boards and vehicle excluded.'
