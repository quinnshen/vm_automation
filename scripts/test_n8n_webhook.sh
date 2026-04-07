#!/usr/bin/env bash

set -euo pipefail

if [[ $# -lt 1 ]]; then
  echo "Usage: $0 <n8n-webhook-url>"
  echo "Example: $0 http://localhost:5678/webhook-test/abc123"
  exit 1
fi

WEBHOOK_URL="$1"

curl -X POST "$WEBHOOK_URL" \
  -H "Content-Type: application/json" \
  -d @n8n/sample_payloads/request_ok.json
echo
