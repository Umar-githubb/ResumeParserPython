import json
import re
import PyPDF2
from docx import Document

class SimpleParser:
    def __init__(self, taxonomy_path='skills_taxonomy.json'):
        with open(taxonomy_path, 'r') as f:
            self.taxonomy = json.load(f)

    def extract_text(self, file_path):
        text = ""
        if file_path.endswith('.pdf'):
            with open(file_path, 'rb') as f:
                pdf = PyPDF2.PdfReader(f)
                for page in pdf.pages:
                    text += page.extract_text() or ""
        return text.lower()

    def get_skills(self, text):
        found_skills = set()
        # Loop through categories (e.g., 'programming_languages')
        for category in self.taxonomy:
            # Loop through skill names (e.g., 'java')
            for skill_name, variations in self.taxonomy[category].items():
                for variation in variations:
                    if re.search(rf'\b{re.escape(variation.lower())}\b', text):
                        found_skills.add(skill_name)
                        break # Move to next skill once one variation is found
        return found_skills