import base64
import hashlib

md5 = lambda s: hashlib.md5(s.encode()).hexdigest()

def encode_session(payload: dict) -> str:
    import json
    raw = json.dumps(payload, separators=(",", ":"))
    return base64.b64encode(raw.encode()).decode()

def decode_session(b64: str) -> dict:
    import json
    raw = base64.b64decode(b64.encode()).decode()
    return json.loads(raw)

def weak_reset_token(email: str) -> str:
    return md5(email)
