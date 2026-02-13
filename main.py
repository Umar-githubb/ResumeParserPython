from parser import SimpleParser
from matcher import SimpleMatcher

def run_app():
    # Use the taxonomy file
    parser = SimpleParser('skills_taxonomy.json')
    matcher = SimpleMatcher()

    # Osmos.ai JD Requirements
    jd_skills = {'python', 'linux', 'api', 'sql'} 
    jd_min_exp = 0  # Job says 0-1 years
    
    # Path to your resume in the screenshot
    resume_path = "Oasis Resume Umar Farooq.pdf" 
    
    raw_text = parser.extract_text(resume_path)
    resume_skills = parser.get_skills(raw_text)
    
    # Now this will find 'api' because 'REST' is a variation in our JSON
    final_score = matcher.calculate_score(resume_skills, jd_skills, 1, jd_min_exp)
    
    print(f"--- Results for Osmos.ai Role ---")
    print(f"Matched Skills: {resume_skills.intersection(jd_skills)}")
    print(f"Missing Skills: {jd_skills - resume_skills}")
    print(f"Overall Match: {final_score}%")

if __name__ == "__main__":
    run_app()