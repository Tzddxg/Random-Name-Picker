#!/usr/bin/env bash
set -euo pipefail

nuitka --standalone --windows-console-mode=disable --output-dir=out --show-progress --plugin-enable=tk-inter --assume-yes-for-downloads main.py
