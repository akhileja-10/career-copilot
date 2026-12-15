import re
from pdf_reader import extract_text
from skills import SKILLS

def clean_text(text):
    text = text.replace("(cid:127)", "•")
    text = re.sub(r"\s+", " ", text)
    return text.strip()

def find_skills(text):
    text = text.lower()
    found = set()
    for skill in SKILLS:
        pattern = r"(?<![a-z0-9])" + re.escape(skill) + r"(?![a-z0-9])"
        if re.search(pattern, text):
            found.add(skill)
    return found

if __name__ == "__main__":
    raw = extract_text("samples/resume.pdf")
    text = clean_text(raw)
    print(sorted(find_skills(text)))