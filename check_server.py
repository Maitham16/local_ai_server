import json
import os
from urllib.request import urlopen

base = os.environ.get("OLLAMA_URL", "http://127.0.0.1:11434")
url = base.rstrip("/") + "/api/tags"
with urlopen(url, timeout=5) as response:
    print("Status:", response.status)
    data = json.load(response)

for model in data["models"]:
    print(model["name"])
