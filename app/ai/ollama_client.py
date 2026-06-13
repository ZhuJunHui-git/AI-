import requests


class OllamaClient:

    def __init__(self, model="qwen3:8b"):
        self.model = model
        self.url = "http://localhost:11434/api/generate"

    def chat(self, prompt):

        response = requests.post(
            self.url,
            json={
                "model": self.model,
                "prompt": prompt,
                "stream": False
            }
        )

        result = response.json()

        print("收到响应")

        return result["response"]