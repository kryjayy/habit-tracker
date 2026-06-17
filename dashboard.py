import requests

response = requests.get("https://bible-api.com/john%203:16")
data = response.json()

print(data["reference"])
print(data["text"])
