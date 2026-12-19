import json
import os
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

base = os.environ.get("OLLAMA_URL", "http://127.0.0.1:11434")
url = base.rstrip("/") + "/api/chat"
model = "qwen3:1.7b"
note = Path(__file__).with_name("project-note.md").read_text(
    encoding="utf-8"
)
question = input("Question: ").strip()
prompt = f"Note:\n{note}\n\nQuestion: {question}"

payload = {
    "model": model,
    "messages": [
        {"role": "system", "content": "Answer using only the note. "
         "If the answer is absent, say the note doesn't say."},
        {"role": "user", "content": prompt},
    ],
    "stream": False,
    "think": False,
}
request = Request(
    url,
    data=json.dumps(payload).encode("utf-8"),
    headers={"Content-Type": "application/json"},
    method="POST",
)

try:
    with urlopen(request, timeout=90) as response:
        reply = json.load(response)
except HTTPError as error:
    raise SystemExit(f"Ollama returned HTTP {error.code}. "
                     f"Check that {model} is installed.") from None
except (URLError, TimeoutError):
    raise SystemExit("Ollama did not reply. Check the server and port.") from None

print(reply["message"]["content"])
