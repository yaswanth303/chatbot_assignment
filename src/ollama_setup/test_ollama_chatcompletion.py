import requests

url = "http://localhost:11434/api/chat"
payload = {
    "model": "llama3.1:8b",
    "stream": False,
    "messages": [
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": "Write a haiku about the ocean."}
    ]
}

response = requests.post(url, json=payload)
data = response.json()

print(data)   # The assistant's reply

#sample output
# {'model': 'llama3.1:latest', 'created_at': '2025-09-20T17:31:18.970783641Z', 
#  'message': {'role': 'assistant', 'content': "Waves crash on the shore\nDeep blue ocean's gentle roar\nPeaceful, wild and free"},
#    'done_reason': 'stop', 'done': True, 'total_duration': 3731087049, 'load_duration': 107526376, 'prompt_eval_count': 29, 'prompt_eval_duration': 162444297, 'eval_count': 21, 'eval_duration': 3459598669}