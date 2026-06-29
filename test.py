# from core.config import MODEL_NAME
# print(MODEL_NAME)



# from core.github_client import GitHubClient

# client = GitHubClient()

# repos = client.get_repositories()

# for repo in repos:
#     print(repo["name"])



# from core.github_client import GitHubClient

# client = GitHubClient()

# readme = client.get_readme("Portfolio")

# print(readme)



# from core.github_client import GitHubClient

# client = GitHubClient()

# repo = client.get_repository("Portfolio")

# print(repo["name"])
# print(repo["language"])
# print(repo["description"])
# print(repo["html_url"])



from tools.github_tool import GitHubTool

tool = GitHubTool()

project = tool.get_project_context("Portfolio")

print(project)