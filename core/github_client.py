import requests
import base64

from core.config import GITHUB_TOKEN, GITHUB_USERNAME

class GitHubClient:
    BASE_URL = "https://api.github.com"
    TIMEOUT = 10

    def __init__(self):
        self.headers = {
            "Authorization": f"Bearer {GITHUB_TOKEN}",
            "Accept": "application/vnd.github+json"
        }
        
    def get_repositories(self):
        url = f"{self.BASE_URL}/users/{GITHUB_USERNAME}/repos"
        response = requests.get(
            url,
            headers=self.headers,
            timeout=self.TIMEOUT
        )
        response.raise_for_status()
        return response.json()
    
    
    def get_readme(self, repository_name: str):
        url = f"{self.BASE_URL}/repos/{GITHUB_USERNAME}/{repository_name}/readme"
        response = requests.get(
            url,
            headers=self.headers,
            timeout=self.TIMEOUT
        )
        response.raise_for_status()
        content = response.json()["content"]
        readme = base64.b64decode(content).decode("utf-8")
        return readme
    
    def get_repository(self, repository_name: str):
        url = f"{self.BASE_URL}/repos/{GITHUB_USERNAME}/{repository_name}"
        response = requests.get(
            url,
            headers=self.headers,
            timeout=self.TIMEOUT
        )
        response.raise_for_status()
        return response.json()
    
    def get_languages(self, repository_name: str):
        url = f"{self.BASE_URL}/repos/{GITHUB_USERNAME}/{repository_name}/languages"
        response = requests.get(
            url,
            headers=self.headers,
            timeout=self.TIMEOUT
        )
        response.raise_for_status()
        return response.json()