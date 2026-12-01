#!/usr/bin/env bash
set -e
cd "$(dirname "$0")"

# 가상환경이 없으면 생성
if [ ! -d venv ]; then
    python3 -m venv venv
fi

# 가상환경이 활성화되어 있지 않은 경우에만 activate
if [ -z "$VIRTUAL_ENV" ]; then
    source venv/bin/activate
fi

pip install -r requirements.txt pyinstaller
python build.py
