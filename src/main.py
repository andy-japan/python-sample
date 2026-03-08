import os
from openai import OpenAI


class LLMClient:
    """OpenAI互換LLMをAPIコールするためのクライアントクラス"""

    def __init__(self, api_key=None, base_url="https://api.openai.com/v1", model="gpt-3.5-turbo"):
        """
        LLMクライアントを初期化する
        
        Args:
            api_key: APIキー。環境変数OPENAI_API_KEYからも取得可能
            base_url: APIエンドポイントURL (デフォルト: OpenAI公式)
            model: 使用するモデル名 (デフォルト: gpt-3.5-turbo)
        """
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        self.base_url = base_url
        self.model = model
        self.client = OpenAI(api_key=self.api_key, base_url=self.base_url)

    def generate_and_print(self, prompt: str):
        """
        引数でプロンプトを受け取り、LLMで回答を生成してPrintする
        
        Args:
            prompt: LLMに送るプロンプト文字列
        """
        response = self.client.chat.completions.create(
            model=self.model,
            messages=[{"role": "user", "content": prompt}]
        )
        print(response.choices[0].message.content)


def hello_world():
    print("Hello, World!")


if __name__ == "__main__":
    hello_world()
