from analyzer import clean_text, find_skills
from pdf_reader import extract_text
from similarity import text_similarity
from embeddings import semantic_match


def match_resume(resume_text, job_text):
    resume_clean = clean_text(resume_text)
    job_clean = clean_text(job_text)

    resume_skills = find_skills(resume_clean)
    job_skills = find_skills(job_clean)

    matched = resume_skills & job_skills
    missing = job_skills - resume_skills
    extra = resume_skills - job_skills

    if job_skills:
        score = round(len(matched) / len(job_skills) * 100)
    else:
        score = 0

    semantic = semantic_match(resume_text, job_text)

    few_skills = len(job_skills) < 3
    if few_skills:
        overall = semantic["semantic_score"]
    else:
        overall = round(0.5 * score + 0.5 * semantic["semantic_score"])

    return {
        "overall": overall,
        "few_skills": few_skills,
        "score": score,
        "text_similarity": text_similarity(resume_clean, job_clean),
        "semantic_score": semantic["semantic_score"],
        "semantic_details": semantic["details"],
        "matched": sorted(matched),
        "missing": sorted(missing),
        "extra": sorted(extra),
    }


if __name__ == "__main__":
    resume = extract_text("samples/resume.pdf")
    with open("samples/job.txt", encoding="utf-8") as f:
        job = f.read()
    print(match_resume(resume, job))