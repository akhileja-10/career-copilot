import re
import numpy as np
from fastembed import TextEmbedding

_model = None


def get_model():
    global _model
    if _model is None:
        _model = TextEmbedding(model_name="BAAI/bge-small-en-v1.5")
    return _model


def embed(texts):
    vectors = np.array(list(get_model().embed(texts)))
    norms = np.linalg.norm(vectors, axis=1, keepdims=True)
    return vectors / norms


def split_chunks(text, min_len=25):
    text = text.replace("(cid:127)", "\n").replace("•", "\n")
    parts = re.split(r"\n+|(?<=[.!?])\s+", text)
    return [p.strip() for p in parts if len(p.strip()) >= min_len]
LOW, HIGH = 0.55, 0.85


def calibrate(sim):
    return max(0, min(100, round((sim - LOW) / (HIGH - LOW) * 100)))


def label(sim):
    if sim >= 0.75:
        return "Strong"
    if sim >= 0.65:
        return "Partial"
    return "Weak"

def semantic_match(resume_text, job_text):
    resume_chunks = split_chunks(resume_text)
    job_chunks = split_chunks(job_text)
    if not resume_chunks or not job_chunks:
        return {"semantic_score": 0, "details": []}

    R = embed(resume_chunks)
    J = embed(job_chunks)
    sims = J @ R.T
    best_idx = sims.argmax(axis=1)
    best_sim = sims.max(axis=1)

    details = []
    for i, chunk in enumerate(job_chunks):
        sim = float(best_sim[i])
        details.append({
            "requirement": chunk,
            "best_resume_line": resume_chunks[best_idx[i]],
            "similarity": round(sim, 2),
            "label": label(sim),
        })

    score = round(sum(calibrate(float(s)) for s in best_sim) / len(best_sim))
    return {"semantic_score": score, "details": details}

    R = embed(resume_chunks)
    J = embed(job_chunks)
    sims = J @ R.T
    best_idx = sims.argmax(axis=1)
    best_sim = sims.max(axis=1)

    details = []
    for i, chunk in enumerate(job_chunks):
        details.append({
            "requirement": chunk,
            "best_resume_line": resume_chunks[best_idx[i]],
            "similarity": round(float(best_sim[i]), 2),
        })

    score = round(float(best_sim.mean()) * 100)
    return {"semantic_score": score, "details": details}


if __name__ == "__main__":
    from pdf_reader import extract_text

    resume = extract_text("samples/resume.pdf")
    with open("samples/job.txt", encoding="utf-8") as f:
        job = f.read()
    result = semantic_match(resume, job)
    print("Semantic score:", result["semantic_score"])
    for d in result["details"]:
        print(d["similarity"], "|", d["requirement"])
        print("      best match:", d["best_resume_line"])