import os
from moviepy.editor import VideoFileClip

def split_video(input_path, segment_length=65, output_folder='split_videos'):
    os.makedirs(output_folder, exist_ok=True)
    video = VideoFileClip(input_path)
    duration = int(video.duration)
    parts = []
    start = 0
    part = 1
    while start < duration and part <= 4:
        end = min(start + segment_length, duration)
        out = os.path.join(output_folder, f'part_{part}.mp4')
        print(f'Splitting {start} -> {end} into {out}')
        clip = video.subclip(start, end)
        clip.write_videofile(out, codec='libx264', audio_codec='aac')
        parts.append(out)
        start += segment_length
        part += 1
    return parts
