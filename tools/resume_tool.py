from parser.resume_parser import ResumeParser
from services.resume_service import ResumeService


class ResumeTool:

    def __init__(self):

        self.service = ResumeService()

        self.parser = ResumeParser()

    def get_resume_context(self):

        pdf = self.service.get_resume_pdf()

        return self.parser.parse(pdf)