from core.github_client import GitHubClient


class GitHubService:

    def __init__(self):
        self.client = GitHubClient()

    def get_repositories(self):
        return self.client.get_repositories()

    def get_repository(self, repository_name: str):
        return self.client.get_repository(repository_name)

    def get_readme(self, repository_name: str):
        return self.client.get_readme(repository_name)
    
    def get_languages(self, repository_name: str):
        return self.client.get_languages(repository_name)
    
    def get_project(self, repository_name: str):
        repository = self.client.get_repository(repository_name)
        readme = self.client.get_readme(repository_name)
        languages = self.client.get_languages(repository_name)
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