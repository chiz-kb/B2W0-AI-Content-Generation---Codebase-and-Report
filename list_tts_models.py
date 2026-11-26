import os, json
from google import genai
# Load API key from .env if not set
if not os.getenv('GEMINI_API_KEY'):
    env_path = os.path.join(os.path.dirname(__file__), '.env')
    if os.path.isfile(env_path):
        with open(env_path) as f:
            for line in f:
                if line.startswith('GEMINI_API_KEY='):
                    os.environ['GEMINI_API_KEY'] = line.strip().split('=', 1)[1]
                    break
client = genai.Client()
# List models via the models service
try:
    models = client.models.list()
    tts_models = []
    for m in models:
        name = getattr(m, 'name', '')
        # check if model name contains 'tts' and supports generate_content
        if 'tts' in name.lower():
            tts_models.append(name)
    print(json.dumps(tts_models, indent=2))
except Exception as e:
    print('Error:', e)
