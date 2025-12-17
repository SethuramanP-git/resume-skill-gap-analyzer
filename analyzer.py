import re
from skill_list import SKILLS

def analyze_resume_jd(resume_text, jd_text):

    resume_text = resume_text.lower()
    jd_text = jd_text.lower()

    resume_skills = set()
    jd_skills = set()

    for skill in SKILLS:
        pattern = r"\b" + re.escape(skill) + r"\b"

        if re.search(pattern, resume_text):
            resume_skills.add(skill)

        if re.search(pattern, jd_text):
            jd_skills.add(skill)

    resume_skills = list(resume_skills)
    jd_skills = list(jd_skills)

    matched_skills = list(set(resume_skills) & set(jd_skills))
    missing_skills = list(set(jd_skills) - set(resume_skills))

    if len(jd_skills) > 0:
        match_percentage = (len(matched_skills) / len(jd_skills)) * 100
    else:
        match_percentage = 0

    return {
        "resume_skills": resume_skills,
        "jd_skills": jd_skills,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "match_percentage": round(match_percentage, 2)
    }
