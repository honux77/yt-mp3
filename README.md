# YouTube 오디오 다운로더 (yt-mp3)

YouTube 영상/재생목록에서 오디오를 추출하는 데스크톱 앱입니다.

## 기능

- **오디오 다운로드** — Opus(원본), MP3, AAC 포맷 지원
- **재생목록 지원** — 미리보기 후 원하는 영상만 선택 다운로드
- **메타데이터 편집** — 아티스트, 앨범, 제목, 트랙번호 일괄/개별 편집
- **썸네일 임베딩** — webp → png 자동 변환 후 오디오 파일에 삽입
- **설정 자동 저장** — 저장 경로, ffmpeg 경로, 오디오 포맷을 기억

## 요구 사항

- Python 3.10+
- ffmpeg (MP3/AAC 변환 시 필요)

### ffmpeg 설치

```bash
# Windows
winget install Gyan.FFmpeg

# macOS
brew install ffmpeg

# Linux
sudo apt install ffmpeg
```

## 설치

[**최신 릴리즈 다운로드**](https://github.com/honux77/yt-mp3/releases/latest)에서 OS에 맞는 파일을 받으세요.

| OS | 파일 | 실행 방법 |
|---|---|---|
| Windows | `yt-mp3-windows.exe` | 더블클릭 |
| macOS | `yt-mp3-macos.zip` | 압축 해제 후 앱 실행 |
| Linux | `yt-mp3-linux` | `chmod +x yt-mp3-linux && ./yt-mp3-linux` |

> **macOS 주의:** 처음 실행 시 보안 경고가 뜨면 `우클릭 → 열기`로 실행하세요.

## 개발 환경 실행

### Windows / Linux

```bash
pip install -r requirements.txt
python yt_mp3.py
```

### macOS

macOS 26 이상에서는 시스템 Python의 tkinter가 정상 동작하지 않을 수 있어, Homebrew Python으로 가상환경을 만들어 사용하는 것을 권장합니다.

```bash
brew install python-tk
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

이후에는 `run.sh`로 실행하면 가상환경이 자동으로 활성화됩니다.

```bash
./run.sh
```

## 빌드 (단일 실행 파일)

```bash
pip install pyinstaller
pyinstaller build.spec
```

## 후원

[![GitHub Sponsors](https://img.shields.io/badge/Sponsor-GitHub-ea4aaa?logo=github)](https://github.com/sponsors/honux77)
[![Buy Me a Coffee](https://img.shields.io/badge/Buy%20Me%20a%20Coffee-FFDD00?logo=buy-me-a-coffee&logoColor=black)](https://buymeacoffee.com/honux77o)

## 라이선스

MIT
