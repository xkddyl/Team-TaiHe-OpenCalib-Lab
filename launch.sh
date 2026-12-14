#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "${BASH_SOURCE[0]}")"
case "${1:-}" in
 A|B) echo 'BLOCKED: full original displays require assets without redistribution clearance. Use room for the empty shell.' >&2;exit 77;;
 room) exec "${ISAAC_PYTHON:-python3}" -IB python/room.py;;
 C|--offline) exec python3 -IB python/lesson.py;;
 ros2|ros2-offline)
   export ROS_LOG_DIR="$(mktemp -d)"
   export ROS_AUTOMATIC_DISCOVERY_RANGE=LOCALHOST ROS_DOMAIN_ID=191
   unset ROS_STATIC_PEERS ROS_DISCOVERY_SERVER ROS_LOCALHOST_ONLY
   args=()
   if [[ $1 == ros2-offline ]];then args+=(--offline);fi
   exec python3 -Bs ros2/counter.py "${args[@]}";;
 *) echo 'Use room | C | ros2 | ros2-offline. Full A/B are BLOCKED.';exit 64;;
esac
