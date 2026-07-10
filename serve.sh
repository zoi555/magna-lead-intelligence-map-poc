#!/usr/bin/env bash
# Serve the POC locally (no external services). Open http://127.0.0.1:8137/index.html
cd "$(dirname "$0")/web" && exec python3 -m http.server 8137 --bind 127.0.0.1
