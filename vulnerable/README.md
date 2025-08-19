# Auth Bypass Lab (Flask)

Laboratório **intencionalmente vulnerável** para estudo de *Authentication Bypass*.

> **Ética**: use apenas em ambiente local/lab. Não execute contra sistemas de terceiros.

## Rodando
```bash
python3 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
python run.py  # http://127.0.0.1:5000
```

## O que praticar
- Username enumeration (`/signup`)
- Brute force (`/login`)
- Logic flaw em reset (`/reset`)
- Cookie tampering (`/admin`)
