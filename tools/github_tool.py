from services.github_service import GitHubService


class GitHubTool:

    def __init__(self):
        self.service = GitHubService()

    def get_project_context(self, project_name: str):

        return self.service.get_project(project_name)