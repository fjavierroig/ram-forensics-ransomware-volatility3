#!/usr/bin/env bash
# Kali analysis setup for the RAM forensics experiments.
set -euo pipefail
sudo apt-get update
sudo apt-get install -y python3 python3-venv python3-pip git yara binutils coreutils
python3 -m venv "$HOME/vol3-venv"
# shellcheck disable=SC1091
source "$HOME/vol3-venv/bin/activate"
pip install --upgrade pip
pip install volatility3
echo "--- record these versions in the experiment register ---"
cat /etc/os-release | head -2
python3 --version
vol --help | head -3 || true
yara --version || true
echo "Activate later with: source ~/vol3-venv/bin/activate"
