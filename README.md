AutoTikTok Railway-ready project
================================

This package contains a Flask web UI and backend pipeline to:
- download latest video from a YouTube channel (yt-dlp)
- split into up to 4 clips of 65s (moviepy)
- upload each clip to TikTok via Selenium (Chromium)

Files:
- Dockerfile: for building image (includes chromium + ffmpeg)
- railway.json: Railway config
- requirements.txt: Python deps
- backend/: pipeline code
- web/: Flask web UI

Usage locally:
- pip install -r requirements.txt
- python web/app.py
- open http://127.0.0.1:5000

Notes:
- For upload to TikTok, you need to login once in the browser when Selenium opens.
- Railway deployment requires Dockerfile build (Railway supports Docker builds).
