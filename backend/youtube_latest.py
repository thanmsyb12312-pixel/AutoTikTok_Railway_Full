import os
from yt_dlp import YoutubeDL

def download_latest_video(channel_url, output_folder='downloads_latest'):
    os.makedirs(output_folder, exist_ok=True)
    # Get playlist/channel entries without download
    ydl_opts_info = {
        'extract_flat': True,
        'skip_download': True,
        'quiet': True,
    }
    with YoutubeDL(ydl_opts_info) as ydl:
        info = ydl.extract_info(channel_url, download=False)
    entries = info.get('entries') or []
    if not entries:
        return None
    # pick first entry (most recent)
    first = entries[0]
    # resolve full url
    video_url = first.get('url') or first.get('webpage_url') or ('https://www.youtube.com/watch?v=' + first.get('id',''))
    # download the video
    ydl_opts_dl = {
        'format': 'mp4',
        'outtmpl': f"{output_folder}/%(title)s.%(ext)s",
    }
    with YoutubeDL(ydl_opts_dl) as ydl:
        info = ydl.extract_info(video_url, download=True)
        filename = ydl.prepare_filename(info)
    return filename
