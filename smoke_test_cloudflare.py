
import os
import time
import requests

from dotenv import load_dotenv

load_dotenv()

api_token = os.getenv("CLOUDFLARE_API_TOKEN")
account_id = os.getenv("CLOUDFLARE_ACCOUNT_ID")

if not api_token or not account_id:
    raise ValueError("Cloudflare credentials are missing from .env")

url = (
    f"https://api.cloudflare.com/client/v4/accounts/"
    f"{account_id}/ai/run/@cf/google/gemma-4-26b-a4b-it"
)

headers = {
    "Authorization": f"Bearer {api_token}",
    "Content-Type": "application/json",
}

payload = {
    "messages": [
        {
            "role": "user",
            "content": "Reply with exactly: Cloudflare smoke test successful."
        }
    ]
}

start_time = time.perf_counter()

try:
    response = requests.post(
        url,
        headers=headers,
        json=payload,
        timeout=60,
    )

    latency = time.perf_counter() - start_time

    print("HTTP Status:", response.status_code)
    print(f"Latency: {latency:.2f} seconds")

    result = response.json()

    if response.ok and result.get("success"):
        # print("Response:", result["result"])
        print("Response:", result["result"]["choices"][0]["message"]["content"])
        print("Cloudflare smoke test successful!")
    else:
        print("Cloudflare smoke test unsuccessful.")
        print("Errors:", result.get("errors"))

except requests.RequestException as error:
    print("Request failed:", error)
