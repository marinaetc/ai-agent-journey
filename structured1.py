import json
import os
import requests

api_key = os.environ.get("GEMINI_API_KEY")

sentence = "paid 4.25 for coffee on Dec 1"
prompt = f"Read this expense note: '{sentence}'. Reply with ONLY a JSON object with the keys name, amount, category. No other text."

url = f"https://generativelanguage.googleapis.com/v1beta/models/gemini-3.5-flash-lite:generateContent?key={api_key}"
body = {"contents": [{"parts": [{"text": prompt}]}]}
response = requests.post(url, json=body, timeout=30)

print("Status code:", response.status_code)
result = response.json()
text = result["candidates"][0]["content"]["parts"][0]["text"]
print(text)

data = json.loads(text)
print(data)
print("amount:", data["amount"], "| type:", type(data["amount"]))

if isinstance(data["amount"], (int, float)):
    print("CHECK PASSED: amount is a number")
else:
    print("CHECK FAILED: amount is not a number")

fake_text = '{"name": "coffee", "amount": "4.25", "category": "food"}'
fake_data = json.loads(fake_text)
print(fake_data)
if isinstance(fake_data["amount"], (int, float)):
    print("FAKE CHECK PASSED: amount is a number")
else:
    print("FAKE CHECK FAILED: amount is not a number")