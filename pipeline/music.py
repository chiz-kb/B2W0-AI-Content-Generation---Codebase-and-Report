import os
import json
import subprocess
import shutil
import logging
from pathlib import Path

# Use relative import to get shared utilities
from .utils import log_model_call, cache_key, retry

logging.basicConfig(level=logging.INFO, format='[%(levelname)s] %(message)s')
logger = logging.getLogger(__name__)

ROOT = Path(__file__).resolve().parents[1]
STORYBOARD_PATH = ROOT / 'storyboard.json'
OUTPUT_DIR = ROOT / 'outputs'
MUSIC_OUTPUT = OUTPUT_DIR / 'music.wav'
CACHE_DIR = ROOT / 'cache' / 'music'

@retry(max_attempts=3, backoff=2)
@retry(max_attempts=3, backoff=2)
def generate_placeholder_music(total_sec: int) -> None:
    """Create a silent WAV of ``total_sec`` seconds as a placeholder.
    Uses the built‑in ``wave`` module to avoid an external ``ffmpeg`` dependency.
    """
    logger.info(f'Generating placeholder music of {total_sec}s')
    import wave, struct
    sample_rate = 44100
    n_frames = total_sec * sample_rate
    nchannels = 2
    sampwidth = 2  # 16‑bit
    with wave.open(str(MUSIC_OUTPUT), 'wb') as wf:
        wf.setnchannels(nchannels)
        wf.setsampwidth(sampwidth)
        wf.setframerate(sample_rate)
        # Write zeros (silence)
        silence = struct.pack('<h', 0) * nchannels
        for _ in range(n_frames):
            wf.writeframes(silence)
    # Log a placeholder model call
    log_model_call('ace-step-1.5-placeholder', {'duration_sec': total_sec})

def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    CACHE_DIR.mkdir(parents=True, exist_ok=True)

    # Compute a cache key based on the list of music cues (or total duration)
    with open(STORYBOARD_PATH, 'r', encoding='utf-8') as f:
        sb = json.load(f)
    total_duration = sum(shot.get('duration_sec', 0) for shot in sb.get('shots', []))
    key = cache_key(str(total_duration).encode())
    cache_path = CACHE_DIR / f"{key}.wav"

    if cache_path.exists():
        logger.info('Music cache hit – copying cached file.')
        shutil.copy2(cache_path, MUSIC_OUTPUT)
    else:
        generate_placeholder_music(total_duration)
        shutil.copy2(MUSIC_OUTPUT, cache_path)
    logger.info('Music stage completed.')

if __name__ == '__main__':
    main()
