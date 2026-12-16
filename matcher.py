from analyzer import clean_text, find_skills
from pdf_reader import extract_text

def match_resume(resume_text, job_text):
    resume_skills = find_skills(clean_text(resume_text))
    job_skills = find_skills(clean_text(job_text))

    matched = resume_skills & job_skills
    missing = job_skills - resume_skills

    if job_skills:
        score = round(len(matched) / len(job_skills) * 100)
    else:
        score = 0

    return {
        "score": score,
        "matched": sorted(matched),
        "missing": sorted(missing),
    }

if __name__ == "__main__":
    resume = extract_text("samples/resume.pdf")
    with open("samples/job.txt", encoding="utf-8") as f:
        job = f.read()
    print(match_resume(resume, job))