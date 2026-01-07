import requests

response = requests.post(
    "http://localhost:11434/api/generate",
    json={
        "model": "deepseek-r1:8b",
        "prompt": "Eres un asistente farmacéutico. Saluda.",
        "stream": False
    }
)

data = response.json()
print(data["response"])
