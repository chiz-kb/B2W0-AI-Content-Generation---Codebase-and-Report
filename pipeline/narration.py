# c:/Users/gemec/OneDrive/Desktop/10x/ch2/pipeline/narration.py
import os
import json
import subprocess
import shutil
import logging
from pathlib import Path

from .utils import log_model_call, cache_key, retry
# import the correct package
from google import genai

# … (API‑key handling stays the same)

# Initialise the client (it reads GEMINI_API_KEY automatically)

import os



# Load API key from environment or .env file
if not os.getenv("GEMINI_API_KEY"):
    env_path = Path(__file__).resolve().parents[1] / ".env"
    if env_path.is_file():
        for line in env_path.read_text(encoding="utf-8").splitlines():
            if line.startswith("GEMINI_API_KEY="):
                _, val = line.split("=", 1)
                os.environ["GEMINI_API_KEY"] = val.strip()
                break
    else:
        logger.error(".env file not found and GEMINI_API_KEY not set")
        raise RuntimeError("Missing Gemini API key")

# Initialise the client (reads GEMINI_API_KEY automatically)
client = genai.Client()

# TTS model – use the client to generate content
from google.genai import types

def synthesize_tts(text: str, language: str = "am-ET") -> bytes:
    """Generate speech using Gemini TTS and return WAV audio bytes.
    Uses default voice and language settings.
    """
    # Build config requesting audio output with a prebuilt voice
    config = types.GenerateContentConfig(
        response_modalities=["AUDIO"],
        speech_config=types.SpeechConfig(
            voice_config=types.VoiceConfig(
                prebuilt_voice_config=types.PrebuiltVoiceConfig(
                    voice_name="Kore"  # you can change to other available voices
                )
            )
        )
    )
    response = client.models.generate_content(
        model="gemini-3.8-flash-tts",
        contents=text,
        config=config,
    )
    if not response.candidates:
        raise RuntimeError("Gemini returned no candidates.")
    for part in response.candidates[0].content.parts:
        if part.inline_data and part.inline_data.data:
            return part.inline_data.data
    raise RuntimeError("Gemini returned no audio data.")
    """Generate speech using Gemini TTS and return WAV audio bytes.
    Uses default voice and language settings.
    """
    # Build a simple config requesting audio output
    config = types.GenerateContentConfig(
        response_modalities=["AUDIO"]
    )
    response = client.models.generate_content(
        model="gemini-3.8-flash-tts",
        contents=text,
        config=config,
    )
    if not response.candidates:
        raise RuntimeError("Gemini returned no candidates.")
    for part in response.candidates[0].content.parts:
        if part.inline_data and part.inline_data.data:
            return part.inline_data.data
    raise RuntimeError("Gemini returned no audio data.")
    """Generate speech using Gemini TTS and return WAV audio bytes."""

    response = client.models.generate_content(
        model="gemini-3.8-flash-tts",
        contents=text,
        config=types.GenerateContentConfig(
            response_modalities=["AUDIO"],
            speech_config={
                "voice_config": {
                    "voice": "Kore"
                }
            },
        ),
    )

    if not response.candidates:
        raise RuntimeError("Gemini returned no candidates.")

    for part in response.candidates[0].content.parts:
        if part.inline_data and part.inline_data.data:
            return part.inline_data.data

    raise RuntimeError("Gemini returned no audio data.")

logging.basicConfig(level=logging.INFO, format='[%(levelname)s] %(message)s')
logger = logging.getLogger(__name__)

ROOT = Path(__file__).resolve().parents[1]
STORYBOARD_PATH = ROOT / "storyboard.json"
OUTPUT_DIR = ROOT / "outputs" / "narration"
CACHE_DIR = ROOT / "cache" / "narration"

# ----------------------------------------------------------------------
# Initialise Gemini – requires GEMINI_API_KEY in the environment
# NOTE: This script requires network access to call Gemini TTS. It must be run outside the sandbox.
# The GEMINI_API_KEY should be set in the environment before execution (e.g., export GEMINI_API_KEY=...).
# The script no longer depends on python-dotenv; ensure the key is available via os.getenv.

# Load the API key from the project's .env file if not already present in the environment
if not os.getenv("GEMINI_API_KEY"):
    env_path = Path(__file__).resolve().parents[1] / ".env"
    if env_path.is_file():
        for line in env_path.read_text(encoding="utf-8").splitlines():
            if line.startswith("GEMINI_API_KEY="):
                _, val = line.split("=", 1)
                os.environ["GEMINI_API_KEY"] = val.strip()
                break
    else:
        logger.error(".env file not found and GEMINI_API_KEY not set")
        raise RuntimeError("Missing Gemini API key")


# try:
#     import google.genai as genai
# except ImportError:
#     logger.error("google-genai package not installed. Install with: pip install google-genai")
#     raise

# Load API key (already done earlier)
API_KEY = os.getenv("GEMINI_API_KEY")
if not API_KEY:
    logger.error("GEMINI_API_KEY environment variable not set.")
    raise RuntimeError("Missing Gemini API key")
# No genai.configure needed – the library reads GEMINI_API_KEY automatically
# Now load the TTS‑enabled model
# Load the TTS‑enabled model using the new API
# GEMINI_TTS_MODEL = genai.GenerativeModel("gemini-1.5-flash-tts")  # TTS model
# ----------------------------------------------------------------------
from google.genai import types

def synthesize_tts(text: str, language: str = "am-ET") -> bytes:
    """Generate speech using Gemini TTS and return WAV audio bytes.
    Uses default voice and language settings.
    """
    # Build config requesting audio output with a prebuilt voice
    config = types.GenerateContentConfig(
        response_modalities=["AUDIO"],
        speech_config=types.SpeechConfig(
            voice_config=types.VoiceConfig(
                prebuilt_voice_config=types.PrebuiltVoiceConfig(
                    voice_name="Kore"  # you can change to other available voices
                )
            )
        )
    )
    response = client.models.generate_content(
        model="gemini-3.8-flash-tts",
        contents=text,
        config=config,
    )
    if not response.candidates:
        raise RuntimeError("Gemini returned no candidates.")
    for part in response.candidates[0].content.parts:
        if part.inline_data and part.inline_data.data:
            return part.inline_data.data
    raise RuntimeError("Gemini returned no audio data.")
    """Generate speech using Gemini TTS and return WAV audio bytes.
    Uses default voice and language settings.
    """
    # Build a simple config requesting audio output
    config = types.GenerateContentConfig(
        response_modalities=["AUDIO"]
    )
    response = client.models.generate_content(
        model="gemini-3.8-flash-tts",
        contents=text,
        config=config,
    )
    if not response.candidates:
        raise RuntimeError("Gemini returned no candidates.")
    for part in response.candidates[0].content.parts:
        if part.inline_data and part.inline_data.data:
            return part.inline_data.data
    raise RuntimeError("Gemini returned no audio data.")
    """Generate speech using Gemini TTS and return WAV audio bytes."""

    response = client.models.generate_content(
        model="gemini-3.8-flash-tts",
        contents=text,
        config=types.GenerateContentConfig(
            response_modalities=["AUDIO"],
            speech_config={
                "voice_config": {
                    "voice": "Kore"
                }
            },
        ),
    )

    if not response.candidates:
        raise RuntimeError("Gemini returned no candidates.")

    for part in response.candidates[0].content.parts:
        if part.inline_data and part.inline_data.data:
            return part.inline_data.data

    raise RuntimeError("Gemini returned no audio data.")
# ----------------------------------------------------------------------
@retry(max_attempts=3, backoff=2)
def process_shot(shot: dict) -> None:
    shot_id = shot["id"]
    narration = shot.get("narration")
    if not narration:
        logger.info(f"Shot {shot_id} has no narration – skipping.")
        return

    # Cache key = hash of the exact narration text
    key = cache_key(narration.encode("utf-8"))
    cache_path = CACHE_DIR / f"{key}.wav"
    output_path = OUTPUT_DIR / f"{shot_id}.wav"

    if cache_path.exists():
        logger.info(f"CACHE HIT – copying cached narration for {shot_id}")
        shutil.copy2(cache_path, output_path)
        return

    logger.info(f"Synthesising narration for {shot_id} via Gemini TTS")
    audio_bytes = synthesize_tts(narration)
    # Write WAV directly (Gemini returns WAV bytes)
    wav_path = OUTPUT_DIR / f"{shot_id}.wav"
    wav_path.parent.mkdir(parents=True, exist_ok=True)
    with open(wav_path, "wb") as f:
        f.write(audio_bytes)
    # Cache the final WAV
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copy2(wav_path, cache_path)

    # Write MP3 to a temp file, then convert to WAV (ffmpeg)
    tmp_mp3 = OUTPUT_DIR / f"{shot_id}_tmp.mp3"
    tmp_mp3.parent.mkdir(parents=True, exist_ok=True)
    with open(tmp_mp3, "wb") as f:
        f.write(mp3_bytes)

    # Convert MP3 → WAV (16‑bit PCM, 44.1 kHz)
    wav_path = OUTPUT_DIR / f"{shot_id}.wav"
    subprocess.run(
        [
            "ffmpeg",
            "-y",
            "-i",
            str(tmp_mp3),
            "-ar",
            "44100",
            "-ac",
            "2",
            "-c:a",
            "pcm_s16le",
            str(wav_path),
        ],
        check=True,
        stdout=subprocess.DEVNULL,
        stderr=subprocess.DEVNULL,
    )
    tmp_mp3.unlink()

    # Cache the final WAV
    CACHE_DIR.mkdir(parents=True, exist_ok=True)
    shutil.copy2(wav_path, cache_path)

    # Log model call (placeholder latency/cost – these could be filled in later)
    log_model_call(
        model_name="gemini-tts-flash",
        parameters={"text": narration, "language": language},
        seed=None,
        latency_ms=None,
        cost_usd=None,
    )
    logger.info(f"Narration for {shot_id} written to {wav_path}")

# ----------------------------------------------------------------------
def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    CACHE_DIR.mkdir(parents=True, exist_ok=True)

    with open(STORYBOARD_PATH, "r", encoding="utf-8") as f:
        storyboard = json.load(f)

    for shot in storyboard.get("shots", []):
        process_shot(shot)

    logger.info("All narration files generated.")


if __name__ == "__main__":
    main()