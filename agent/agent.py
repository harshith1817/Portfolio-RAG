from llm.client import LLMClient
from llm.prompts import SYSTEM_PROMPT


class PortfolioAgent:

    def __init__(self):
        self.llm = LLMClient()

    def chat(self, question: str):

        messages = [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": question
            }
        ]

        return self.llm.generate(messages)