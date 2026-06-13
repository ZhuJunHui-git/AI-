import requests
import json

class CaseGenerator:


    def generate_keywords(self, count=5):

        prompt = f"""
    ```

    请生成{count}个适合抖音搜索测试的关键词。

    要求：

    1. 每个关键词2~6个字
    2. 返回JSON数组
    3. 不要解释

    例如：

    [
    "口红试色",
    "洗衣凝珠"
    ]
    """


        response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "qwen3:8b",
                "prompt": prompt,
                "stream": False
            }
        )

        result = response.json()

        return json.loads(result["response"])

