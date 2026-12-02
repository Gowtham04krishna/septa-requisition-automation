import re
import fitz


class SeptaRequisitionParser:

    def __init__(self, pdf_path):

        self.pdf_path = pdf_path
        self.text = self._read_pdf()

    def _read_pdf(self):
        """
        Reads the entire PDF into one string.
        """

        doc = fitz.open(self.pdf_path)

        text = ""

        for page in doc:
            text += page.get_text()

        doc.close()

        return text

    def get_value(self, field):

        pattern = rf"{re.escape(field)}\s*(.*?)\s*(?=\n[A-Z][A-Za-z ]+\n|$)"

        match = re.search(
            pattern,
            self.text,
            re.DOTALL
        )

        if match:
            return " ".join(match.group(1).split())

        return ""

    def extract_header(self):

        return {

            "Open Date":
                self.get_value("Open Date"),

            "Close Date":
                self.get_value("Close Date"),

            "Close Time":
                self.get_value("Close Time"),

            "Requisition No.":
                self.get_value("Requisition No"),

            "Septa Commodity Code":
                self.get_value("Commodity Code")
        }

    def extract_line_items(self):

        return []

    def parse(self):

        header = self.extract_header()

        lines = self.extract_line_items()

        rows = []

        for line in lines:

            row = header.copy()

            row.update(line)

            rows.append(row)

        return rows