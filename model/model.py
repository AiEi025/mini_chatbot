
import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

TARGET_MODEL = "gpt-6-astra"


class Llm_model:
    def __init__(
        self,
        model_name: str = TARGET_MODEL,
        reasoning_effort: str = "high",
        temperature: float = 0.3,
    ):
        load_dotenv()

        self.model_name = model_name
        self.temperature = temperature
        self.reasoning_effort = reasoning_effort

    def chose_model(self):

        model_name = self.model_name.lower()

        # مدل‌های قدیمی DeepSeek و ChatGPT به مدل مقصد منتقل می‌شوند.
        if (
            "deepseek" in model_name
            or model_name.startswith("gpt")
            or "chatgpt" in model_name
            or "openai" in model_name
        ):
            model_name = TARGET_MODEL

        if model_name == "openrouter":
            return ChatOpenAI(
                api_key=os.environ.get("OPENROUTER_API_KEY"),
                base_url="https://openrouter.ai/api/v1",
                model="openrouter/free",
                temperature=self.temperature,
                timeout=30,
            )

        elif model_name == "toptool":
            return ChatOpenAI(
                api_key=os.environ.get("TOPTOOLS_API_KEY"),
                base_url="https://top-tools-ai.com/api/v1",
                model="Top-Tools-Ai",
                temperature=self.temperature,
                timeout=120,
                max_retries=3,
            )

        # اتصال اصلی از طریق AgentRouter
        api_key = os.environ.get("AGENTROUTER_API_KEY")
        base_url = os.environ.get("OPENAI_BASE_URL")

        if not api_key:
            raise ValueError("AGENTROUTER_API_KEY is not configured.")

        if not base_url:
            raise ValueError("OPENAI_BASE_URL is not configured.")

        return ChatOpenAI(
            model=model_name,
            api_key=api_key,
            base_url=base_url,
            temperature=self.temperature,
            timeout=120,
            max_retries=2,
            reasoning_effort=self.reasoning_effort,
        )
