# -*- mode: python ; coding: utf-8 -*-

a = Analysis(
    ['yt_mp3.py'],
    pathex=[],
    binaries=[],
    datas=[],
    hiddenimports=[
        'mutagen',
        'mutagen.mp3',
        'mutagen.id3',
        'mutagen.oggopus',
        'mutagen.mp4',
        'yt_dlp',
    ],
    hookspath=[],
    hooksconfig={},
    runtime_hooks=[],
    excludes=[],
    noarchive=False,
)

pyz = PYZ(a.pure)

exe = EXE(
    pyz,
    a.scripts,
    a.binaries,
    a.datas,
    [],
    name='yt-mp3',
    debug=False,
    bootloader_ignore_signals=False,
    strip=False,
    upx=True,
    console=False,
    windowed=True,
)
