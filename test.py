# from clients.github_client import GitHubClient

# client = GitHubClient()

# repos = client.get_repositories()

# print(f"Found {len(repos)} repositories\n")

# for repo in repos:
#     print(repo["name"])
    
    
    

# from services.github_service import GitHubService

# service = GitHubService()

# print(service.get_portfolio_file("projects")[:500])




# from services.resume_service import ResumeService

# service = ResumeService()

# resume = service.get_resume()

# print(resume)




# from tools.resume_tool import ResumeTool

# tool = ResumeTool()

# print(
#     tool.execute(
#         "skills",
#         {}
#     )
# )



# from tools.github_tool import GitHubTool

# tool = GitHubTool()

# print(
#     tool.execute(
#         "portfolio_file",
#         {
#             "section": "projects"
#         }
#     )[:1000]
# )



# from agent.planner import Planner

# planner = Planner()

# plan = planner.plan(
#     "Tell me about your Portfolio AI Agent"
# )

# print(plan)



from agent.executor import Executor

plan = {
    "plan": [
        {
            "tool": "github",
            "action": "portfolio_file",
            "parameters": {
                "section": "projects"
            }
        }
    ]
}

executor = Executor()

contexts = executor.execute(plan)

# print(contexts)





# from services.github_service import GitHubService

# service = GitHubService()

# print(
#     service.get_portfolio_file("projects")
# )



# from tools.github_tool import GitHubTool

# tool = GitHubTool()

# print(
#     tool.execute(
#         "portfolio_file",
#         {
#             "section": "projects"
#         }
#     )
# )





# from agent.executor import Executor
# from agent.context_formatter import ContextFormatter

# plan = {
#     "plan": [
#         {
#             "tool": "github",
#             "action": "portfolio_file",
#             "parameters": {
#                 "section": "projects"
#             }
#         }
#     ]
# }

# executor = Executor()

# contexts = executor.execute(plan)

# formatter = ContextFormatter()

# formatted_context = formatter.format(contexts)

# print(formatted_context)




# from agent.response_generator import ResponseGenerator

# generator = ResponseGenerator()

# print(
#     generator.generate(
#         # "Tell me about your Portfolio AI Agent",
#         # "When did harshith use github lately",
#         "what is his recent project",
#         contexts
#     )
# )



from agent.portfolio_agent import PortfolioAgent

agent = PortfolioAgent()

response = agent.chat(
    "Tell me about your ML Drift Monitor project."
    # "What certifications does harshith have?"
)

print(response)





# from agent.executor import Executor
# from agent.context_formatter import ContextFormatter
# from agent.response_generator import ResponseGenerator

# plan = {
#     "plan": [
#         {
#             "tool": "github",
#             "action": "portfolio_file",
#             "parameters": {
#                 "section": "projects"
#             }
#         }
#     ]
# }

# executor = Executor()
# contexts = executor.execute(plan)

# formatter = ContextFormatter()
# formatted = formatter.format(contexts)

# print("========== CONTEXT ==========")
# print(formatted)

# generator = ResponseGenerator()

# response = generator.generate(
#     "Tell me about your ML Drift Monitor project.",
#     contexts
# )

# print("\n========== RESPONSE ==========")
# print(response)