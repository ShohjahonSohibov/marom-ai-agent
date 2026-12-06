#!/bin/sh
set -eu
[ "${MAROM_SEND_APPROVED:-}" = "1" ] || { echo "blocked: notification approval required" >&2; exit 2; }
