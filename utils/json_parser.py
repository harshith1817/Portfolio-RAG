import json
from utils.json_parser import JSONParser


class JSONParser:

    @staticmethod
    def parse(response: str):

        response = response.strip()

        if response.startswith("```json"):
            response = response[len("```json"):]

        if response.endswith("```"):
            response = response[:-3]

        response = response.strip()

        return JSONParser.parse(response)