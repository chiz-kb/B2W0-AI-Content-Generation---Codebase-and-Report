import os, json
from google import genai
# Load .env if needed
env_path = os.path.join(os.path.dirname(__file__), '.env')
if not os.getenv('GEMINI_API_KEY') and os.path.isfile(env_path):
    with open(env_path) as f:
        for line in f:
            if line.startswith('GEMINI_API_KEY='):
                _, val = line.strip().split('=', 1)
                os.environ['GEMINI_API_KEY'] = val
                break
client = genai.Client()
models = client.list_models()
# Filter for models that support generate_content and AUDIO modality
tts_models = []
for m in models:
    # Some models have 'display_name' and 'name'
    try:
        if getattr(m, 'supports_generate_content', False):
            # Check if model supports audio; we can inspect 'supported_generation_modes' maybe
            # For simplicity include any model with 'tts' or 'audio' in name
            if 'tts' in m.name.lower() or 'audio' in m.name.lower():
                tts_models.append(m.name)
    except Exception:
        pass
print(json.dumps(tts_models, indent=2))
