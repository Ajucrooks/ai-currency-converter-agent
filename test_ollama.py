
import requests

OLLAMA_URL = "http://localhost:11434/api/chat"

payload = {
    "model": "llama3.2:3b",
    "messages": [
        {
            "role": "user",
            "content": "What is currency conversion? Answer in one sentence."
        }
    ],
    "stream": False
}

try:
    response = requests.post(
        OLLAMA_URL,
        json=payload,
        timeout=60
    )

    response.raise_for_status()

    result = response.json()

    print("\nOllama response:")
    print(result["message"]["content"])

except requests.exceptions.ConnectionError:
    print("ERROR: Cannot connect to Ollama.")

except requests.exceptions.Timeout:
    print("ERROR: Ollama request timed out.")

except requests.exceptions.RequestException as e:
    print(f"ERROR: Ollama API failed: {e}")

except (KeyError, ValueError):
    print("ERROR: Unexpected response from Ollama.")
