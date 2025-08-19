#!/usr/bin/env bash
URL=${1:-http://127.0.0.1:5000/signup}
ffuf -w /usr/share/wordlists/SecLists/Usernames/Names/names.txt      -X POST -d "username=FUZZ&email=a@a.com&password=x"      -H "Content-Type: application/x-www-form-urlencoded"      -u "$URL" -mr "username already exists"
