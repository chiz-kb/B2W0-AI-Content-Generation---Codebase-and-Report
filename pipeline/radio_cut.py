import os, sys
import json
import subprocess
import shutil
import logging
from pathlib import Path

# Use imageio-ffmpeg bundled binary instead of system ffmpeg
import imageio_ffmpeg
FFMPEG = imageio_ffmpeg.get_ffmpeg_exe()

from pipeline import utils
log_model_call = utils.log_model_call
cache_key = utils.cache_key
retry = utils.retry



logging.basicConfig(level=logging.INFO, format='[%(levelname)s] %(message)s')
logger = logging.getLogger(__name__)

ROOT = Path(__file__).resolve().parents[2]
STORYBOARD_PATH = ROOT / 'storyboard.json'
NARRATION_DIR = ROOT / 'outputs' / 'narration'
MUSIC_PATH = ROOT / 'outputs' / 'music.wav'
OUTPUT_DIR = ROOT / 'outputs'
RADIO_CUT_VIDEO = OUTPUT_DIR / 'radio_cut.mp4'
CACHE_DIR = ROOT / 'cache' / 'radio_cut'

@retry(max_attempts=3, backoff=2)
def concat_audios(audio_paths, output_path):
    """Concatenate multiple wav files using ffmpeg concat demuxer."""
    list_file = OUTPUT_DIR / 'audio_list.txt'
    with open(list_file, 'w', encoding='utf-8') as f:
        for p in audio_paths:
            f.write(f"file '{p.resolve()}'\n")
    cmd = [
        FFMPEG, '-y', '-f', 'concat', '-safe', '0', '-i', str(list_file),
        '-c', 'copy', str(output_path)
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    list_file.unlink()


@retry(max_attempts=3, backoff=2)
def mix_narration_music(narration_path, music_path, output_path):
    """Mix narration over music, ducking music volume to 30% using ffmpeg."""
    cmd = [
        FFMPEG, '-y',
        '-i', str(narration_path),
        '-i', str(music_path),
        '-filter_complex', "[1:a]volume=0.3[a1];[0:a][a1]amix=inputs=2:duration=first:dropout_transition=2[a]",
        '-map', '0:v?', '-map', '[a]',
        '-c:v', 'copy', '-c:a', 'aac', str(output_path)
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    mixed.export(output_path, format="wav")


@retry(max_attempts=3, backoff=2)
def generate_black_video(duration_sec, output_path, resolution='1280x720'):
    """Create a black video of given duration and resolution."""
    cmd = [
        'ffmpeg', '-y', '-f', 'lavfi', '-i', f'color=c=black:s={resolution}:d={duration_sec}',
        '-c:v', 'libx264', '-pix_fmt', 'yuv420p', str(output_path)
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

def main():
    # Ensure prerequisite stages have run
    if not MUSIC_PATH.exists():
        logger.info('Music not found, running music stage...')
        from pipeline import music as music_stage
        music_stage.main()

    if not NARRATION_DIR.exists():
        logger.info('Narration directory missing, creating it...')
        NARRATION_DIR.mkdir(parents=True, exist_ok=True)
    if not any(NARRATION_DIR.iterdir()):
        logger.info('No narration files found, running narration stage...')
        from pipeline import narration as narration_stage
        narration_stage.main()

    # Load storyboard and collect narration wavs in order
    with open(STORYBOARD_PATH, 'r', encoding='utf-8') as f:
        sb = json.load(f)
    narration_files = []
    total_duration = 0
    for shot in sb.get('shots', []):
        dur = shot.get('duration_sec', 0)
        total_duration += dur
        nid = shot['id']
        wav_path = NARRATION_DIR / f"{nid}.wav"
        if wav_path.exists():
            narration_files.append(wav_path)
        else:
            # If a shot has no narration, use silence of its duration
            silent_path = OUTPUT_DIR / f"silence_{nid}.wav"
            subprocess.run([
                'ffmpeg', '-y', '-f', 'lavfi', '-i', f'anullsrc=channel_layout=stereo:sample_rate=44100',
                '-t', str(dur), '-c:a', 'pcm_s16le', str(silent_path)
            ], check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
            narration_files.append(silent_path)

    # Concatenate narration
    concatenated_narr = OUTPUT_DIR / 'concatenated_narr.wav'
    concat_audios(narration_files, concatenated_narr)

    # Mix with music
    mixed_audio = OUTPUT_DIR / 'mixed_audio.wav'
    mix_narration_music(concatenated_narr, MUSIC_PATH, mixed_audio)

    # Generate black video of total duration
    black_video = OUTPUT_DIR / 'black_video.mp4'
    generate_black_video(total_duration, black_video)

    # Combine video and mixed audio
    cmd = [
        'ffmpeg', '-y', '-i', str(black_video), '-i', str(mixed_audio),
        '-c:v', 'copy', '-c:a', 'aac', str(RADIO_CUT_VIDEO)
    ]
    subprocess.run(cmd, check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)

    # Log model call for assembly (placeholder)
    log_model_call('ffmpeg-radio-cut', {'steps': ['concat', 'mix', 'black_video']})
    logger.info(f'Radio cut video created at {RADIO_CUT_VIDEO}')

if __name__ == '__main__':
    import sys
    main()
