from io import BytesIO
from pypdf import PdfReader


class ResumeParser:

    def parse(self, pdf_data: bytes) -> str:
        """
        Extracts text from a PDF.

        Parameters
        ----------
        pdf_data : bytes
            PDF file in bytes.

        Returns
        -------
        str
            Extracted text.
        """

        pdf_stream = BytesIO(pdf_data)

        reader = PdfReader(pdf_stream)

        text = ""

        for page in reader.pages:
            page_text = page.extract_text()

            if page_text:
                text += page_text + "\n"

        return text.strip()