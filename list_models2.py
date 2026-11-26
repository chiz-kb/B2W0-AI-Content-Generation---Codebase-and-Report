import os, json
from google import genai
# Ensure API key
env_path = os.path.join(os.path.dirname(__file__), '.env')
if not os.getenv('GEMINI_API_KEY') and os.path.isfile(env_path):
    with open(env_path) as f:
        for line in f:
            if line.startswith('GEMINI_API_KEY='):
                _, val = line.strip().split('=', 1)
                os.environ['GEMINI_API_KEY'] = val
                break
# List models via genai SDK
models = genai.list_models()
# Filter for audio TTS models
tts = []
for m in models:
    # m.name e.g., 'models/gemini-1.5-flash-tts'
    name = getattr(m, 'name', '')
    # Check supports generate_content and audio modality
    if name and 'tts' in name.lower():
        tts.append(name)
print(json.dumps(tts, indent=2))
