class SimpleMatcher:
    def __init__(self):
        # Weights now total 1.0 (100%)
        self.weights = {
            'skills': 0.7,      # 70% weight on matching skills
            'experience': 0.3   # 30% weight on years of exp
        }

    def calculate_score(self, resume_skills, jd_skills, resume_exp, jd_min_exp):
        # 1. Skill Score
        if not jd_skills:
            skill_score = 1.0
        else:
            matches = resume_skills.intersection(jd_skills)
            skill_score = len(matches) / len(jd_skills)

        # 2. Experience Score (Simple binary check)
        exp_score = 1.0 if resume_exp >= jd_min_exp else (resume_exp / jd_min_exp if jd_min_exp > 0 else 1.0)

        # 3. Total
        total = (skill_score * self.weights['skills']) + (exp_score * self.weights['experience'])
        return round(total * 100, 2)