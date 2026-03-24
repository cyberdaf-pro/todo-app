#!/usr/bin/env bash
set -e

ROOT="$(cd "$(dirname "$0")" && pwd)"

echo "==> Installing Python dependencies…"
pip3 install -r "$ROOT/requirements.txt" -q

echo "==> Installing frontend dependencies…"
cd "$ROOT/frontend"
npm install --silent

echo "==> Building React frontend…"
npm run build --silent

cd "$ROOT"
echo ""
echo "==> Starting server → http://localhost:8080"
python3 main.py
