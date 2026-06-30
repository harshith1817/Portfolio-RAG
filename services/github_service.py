import base64

from clients.github_client import GitHubClient
from parsers.github_readme_parser import GitHubReadmeParser
from core.config import GITHUB_PORTFOLIO_REPOSITORY


class GitHubService:

    PORTFOLIO_REPOSITORY = GITHUB_PORTFOLIO_REPOSITORY

    PORTFOLIO_FILES = {
        "projects": "Frontend/src/pages/Projects/index.jsx",
        "about": "Frontend/src/pages/About/index.jsx",
        "skills": "Frontend/src/pages/About/index.jsx",
        "certifications": "Frontend/src/pages/Certifications/index.jsx",
        "contact": "Frontend/src/Footer.jsx"
    }

    def __init__(self):
        self.client = GitHubClient()
        self.parser = GitHubReadmeParser()

    # ---------------------------------------------------------
    # Repository APIs
    # ---------------------------------------------------------

    def get_repositories(self):
        return self.client.get_repositories()

    def get_repository(self, repository_name: str):
        return self.client.get_repository(repository_name)

    def get_languages(self, repository_name: str):
        return self.client.get_languages(repository_name)

    # ---------------------------------------------------------
    # README
    # ---------------------------------------------------------

    def get_readme(self, repository_name: str):

        response = self.client.get_readme(repository_name)

        content = base64.b64decode(
            response["content"]
        ).decode("utf-8")

        return self.parser.parse(content)

    # ---------------------------------------------------------
    # Portfolio Source Files
    # ---------------------------------------------------------

    def get_portfolio_file(self, section: str):

        path = self.PORTFOLIO_FILES.get(section.lower())

        if path is None:
            raise ValueError(f"Unknown portfolio section: {section}")

        response = self.client.get_file_content(
            repository_name=self.PORTFOLIO_REPOSITORY,
            path=path
        )

        return base64.b64decode(
            response["content"]
        ).decode("utf-8")

    # ---------------------------------------------------------
    # Project Context
    # ---------------------------------------------------------

    def get_project(self, repository_name: str):

        repository = self.get_repository(repository_name)
        readme = self.get_readme(repository_name)
        languages = self.get_languages(repository_name)

        return {
            "name": repository["name"],
            "description": repository["description"],
            "primary_language": repository["language"],
            "languages": languages,
            "url": repository["html_url"],
            "updated_at": repository["updated_at"],
            "topics": repository.get("topics", []),
            "readme": readme
        }