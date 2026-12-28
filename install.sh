#!/usr/bin/env bash
set -Eeuo pipefail
cd "$(dirname "$0")"
if [[ $EUID -eq 0 ]]; then
  echo "Run this installer as a normal sudo-capable user, not directly as root."
  exit 1
fi
if ! grep -qi ubuntu /etc/os-release; then
  echo "Ubuntu is required for this installer."
  exit 1
fi
sudo apt-get update
sudo apt-get install -y python3 python3-venv python3-pip build-essential
python3 -m venv .venv
. .venv/bin/activate
python -m pip install --upgrade pip
pip install -r requirements.txt
mkdir -p data logs backups
chmod 700 data logs backups
python -c "import asyncio; from core.database import initialize_database; asyncio.run(initialize_database())"
if [[ ! -f config.json ]]; then
  python bot.py --setup
else
  echo "Existing config.json found; leaving it untouched."
fi
chmod 600 config.json 2>/dev/null || true
echo "Setup complete. Start with: .venv/bin/python bot.py"
