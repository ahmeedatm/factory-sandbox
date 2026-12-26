#!/bin/sh
# Ouvre la page du bac. 0 : elle vit ; 1 : elle est cassée ; 3 : pas de navigateur.
[ -x "${SF_NAVIGATEUR:-}" ] && command -v agent-browser >/dev/null || exit 3
t=$(mktemp -d /dev/shm/bac.XXXXXX) || exit 3
export TMPDIR="$t" AGENT_BROWSER_SOCKET_DIR="$t" AGENT_BROWSER_EXECUTABLE_PATH="$SF_NAVIGATEUR" AGENT_BROWSER_ARGS="--no-sandbox,--disable-gpu"
python3 page.py 8124 2>"$t/log" &
trap 'agent-browser close >/dev/null 2>&1; kill $!; rm -r -f "$t"' EXIT
sleep 1
agent-browser open || exit 3
agent-browser open http://127.0.0.1:8124 || { cat "$t/log"; exit 1; }
agent-browser wait --text "Panier du bac" || { cat "$t/log"; exit 1; }
agent-browser screenshot "$SF_CAPTURE"
