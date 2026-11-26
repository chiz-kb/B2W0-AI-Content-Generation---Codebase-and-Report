import os, json
import google.genai as genai
# Load API key if missing
if not os.getenv('GEMINI_API_KEY'):
    env_path = os.path.join(os.path.dirname(__file__), '.env')
    if os.path.isfile(env_path):
        with open(env_path) as f:
            for line in f:
                if line.startswith('GEMINI_API_KEY='):
                    os.environ['GEMINI_API_KEY'] = line.strip().split('=',1)[1]
                    break
# List models
try:
    models = genai.list_models()
    tts = [m.name for m in models if 'tts' in m.name.lower()]
    print(json.dumps(tts, indent=2))
except Exception as e:
    print('Error listing models:', e)
