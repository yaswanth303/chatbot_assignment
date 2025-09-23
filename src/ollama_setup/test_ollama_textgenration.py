import requests
import json

# Ollama API endpoint
url = "http://localhost:11434/api/generate"

# Request payload
payload = {
    "model": "llama3.1:8b",   # or llama2:7b, llama2:13b etc.
    "prompt": "What is PII and PHI?"
}

# Send request
response = requests.post(url, json=payload, stream=False)

print('response',response["response"])
# Stream and print responses
for line in response.iter_lines():
    # print('hello')
    if line:
        data = json.loads(line.decode("utf-8"))
        if "response" in data:
            print(data["response"], end="", flush=True)

print("\n---\nDone.")
