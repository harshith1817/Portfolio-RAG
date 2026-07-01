from tools.base_tool import BaseTool
from services.resume_service import ResumeService


class ResumeTool(BaseTool):

    def __init__(self):
        self.service = ResumeService()

    def execute(self, action: str, parameters: dict):

        if action == "education":
            return self.service.get_education()

        elif action == "skills":
            return self.service.get_skills()

        elif action == "experience":
            return self.service.get_experience()

        elif action == "projects":
            return self.service.get_projects()

        elif action == "certifications":
            return self.service.get_certifications()

        elif action == "summary":
            return self.service.get_resume_summary()

        raise ValueError(f"Unsupported Resume action: {action}")