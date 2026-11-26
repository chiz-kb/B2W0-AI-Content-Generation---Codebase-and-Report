
import os
import time

from dotenv import load_dotenv
from google import genai

# Load environment variables from .env
load_dotenv()

# Retrieve API key
api_key = os.getenv("GEMINI_API_KEY")

if not api_key:
    raise ValueError("GEMINI_API_KEY is missing from .env")

# Initialize Gemini client
client = genai.Client(api_key=api_key)

# Simple test prompt
prompt = "Reply with exactly: Gemini smoke test successful."

# Measure request latency
start_time = time.perf_counter()

response = client.models.generate_content(
    model="gemini-3.1-flash-lite",
    contents=prompt,
)

latency = time.perf_counter() - start_time

# Display results
print("Response:", response.text)
print(f"Latency: {latency:.2f} seconds")
