"""yt-mp3 단일 실행 파일(.exe) 빌드 스크립트.

사용법:
    python build.py
"""

import PyInstaller.__main__

PyInstaller.__main__.run([
    'build.spec',
    '--clean',
])
