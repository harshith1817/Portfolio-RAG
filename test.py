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



# from tools.github_tool import GitHubTool

# tool = GitHubTool()

# project = tool.get_project_context("Portfolio")

# print(project)



# from agent.router import AgentRouter

# router = AgentRouter()

# print(router.route("Tell me about your Portfolio project"))

# print(router.route("What certifications do you have?"))

# print(router.route("Tell me about your education"))



# from agent.planner import Planner
# from agent.executor import Executor

# planner = Planner()

# executor = Executor()

# plan = planner.plan(
#     "Tell me about my Portfolio project."
# )

# contexts = executor.execute(plan)

# print(contexts)



# from agent.planner import Planner

# planner = Planner()

# plan = planner.plan(
#     "Tell me about my Portfolio project."
# )

# print(plan)



# from agent.planner import Planner
# from agent.executor import Executor

# planner = Planner()
# executor = Executor()

# plan = planner.plan(
#     "Tell me about my Portfolio project."
# )

# contexts = executor.execute(plan)

# print(contexts)




# from agent.response_generator import ResponseGenerator
# from agent.planner import Planner
# from agent.executor import Executor

# planner = Planner()
# executor = Executor()
# generator = ResponseGenerator()

# query = "Tell me about my Portfolio project."
# # query = "What did frontend deployed of portfolio project?"

# plan = planner.plan(query)

# contexts = executor.execute(plan)

# answer = generator.generate(
#     query=query,
#     contexts=contexts
# )

# print(answer)



from services.github_service import GitHubService

service = GitHubService()

print(service.get_portfolio_file("projects")[:500])