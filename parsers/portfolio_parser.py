from llm.client import LLMClient
from utils.json_parser import JSONParser
from agent.system_prompts.portfolio_parser_prompt import (
    PORTFOLIO_PARSER_PROMPT,
)


class PortfolioParser:

    def __init__(self):
        self.llm = LLMClient()

    def parse(self, section: str, jsx: str):

        messages = [
            {
                "role": "system",
                "content": PORTFOLIO_PARSER_PROMPT
            },
            {
                "role": "user",
                "content": f"""
Portfolio Section:
{section}

React Component Source Code:

{jsx}

Extract the information and return ONLY valid JSON.
"""
            }
        ]

        response = self.llm.generate(messages)

        return JSONParser.parse(response)