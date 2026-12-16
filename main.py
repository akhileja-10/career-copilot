import io
from fastapi import FastAPI, UploadFile, File, Form, HTTPException
from pdf_reader import extract_text
from matcher import match_resume

app = FastAPI(title="Career Copilot")

@app.get("/")
def home():
    return {"message": "Career Copilot is running"}

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/analyze")
async def analyze(resume: UploadFile = File(...), job_description: str = Form(...)):
    if not resume.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Please upload a PDF file")
    contents = await resume.read()
    resume_text = extract_text(io.BytesIO(contents))
    return match_resume(resume_text, job_description)