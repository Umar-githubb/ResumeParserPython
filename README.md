Simplified Resume Parser & Matcher
A lightweight Python-based tool designed to automate the screening of resumes against specific job descriptions. This project was developed as a hands-on exercise in Python programming, regex-based text extraction, and system optimization.

🚀 Overview
This system parses PDF/DOCX resumes and compares them against a job description (JD) using a custom Skills Taxonomy. It was built to demonstrate a proactive approach to technical problem-solving and automation.

✨ Key Features
Text Extraction: Seamlessly extracts data from multiple file formats using PyPDF2 and python-docx.

Synonym Mapping: Utilizes a skills_taxonomy.json to recognize variations of technical terms (e.g., matching "RESTful" to "API" or "MySQL" to "SQL").

Weighted Scoring: Calculates a match percentage based on the presence of required skills and years of experience.

Optimized Performance: A linear, non-blocking pipeline designed for speed and low resource consumption.

🛠️ Tech Stack
Language: Python

Libraries: PyPDF2, python-docx, re (Regex), JSON

Environment: Linux / VS Code

📋 Installation & Usage
Clone the project and navigate to the directory.

Install dependencies:

Run the application:

🧠 Technical Learnings
During the development of this tool, I encountered a "0% Match" issue where the system failed to identify skills like SQL and Linux due to PDF formatting constraints.

Resolution: I debugged the regex logic and implemented a more robust JSON-based taxonomy to handle keyword variations and boundary cases. This experience improved my proficiency in debugging Python scripts and managing technical documentation—core skills required for effective Tech Support.
