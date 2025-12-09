import os
import sys
import json
from youtube_latest import download_latest_video
from video_splitter import split_video
from tiktok_upload_auto import upload_to_tiktok_auto

def process_and_upload_pipeline(channel_url, caption="Auto Upload", max_parts=4):
    print("🔽 Downloading latest video from:", channel_url)
    video = download_latest_video(channel_url)
    if not video or not os.path.exists(video):
        print(json.dumps({"status":"error","message":"Download failed"}))
        return {"status":"error","message":"Download failed"}

    print("📁 Downloaded:", video)
    print("✂️ Splitting video into parts (65s)...")
    clips = split_video(video, segment_length=65, output_folder="split_videos")
    print("📁 Clips:", clips)

    results = []
    for idx, clip in enumerate(clips[:max_parts]):
        cap = f"{caption} | Part {idx+1}"
        print(f"📤 Uploading part {idx+1}: {clip}")
        res = upload_to_tiktok_auto(clip, caption=cap, wait_login=True, headless=False)
        results.append({"clip": clip, "upload": res})
    out = {"status":"ok", "original": video, "clips": clips, "results": results}
    print(json.dumps(out))
    return out

if __name__ == '__main__':
    if len(sys.argv) > 1:
        channel = sys.argv[1]
    else:
        print("Usage: python main.py <channel_url>")
        sys.exit(1)
    caption = sys.argv[2] if len(sys.argv) > 2 else "Auto Upload"
    process_and_upload_pipeline(channel, caption)
