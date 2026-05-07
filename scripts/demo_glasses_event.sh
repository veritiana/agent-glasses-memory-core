#!/usr/bin/env bash
set -euo pipefail

curl -sS -X POST "http://localhost:8000/api/v1/glasses/events" \
  -H "Content-Type: application/json" \
  --data @examples/glasses-event.json | python -m json.tool
