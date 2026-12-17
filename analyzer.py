import re
from pdf_reader import extract_text
from skills import SKILLS


def build_lookup():
    lookup = {}
    for canonical, aliases in SKILLS.items():
        lookup[canonical] = canonical
        for alias in aliases:
            lookup[alias] = canonical
    return lookup


LOOKUP = build_lookup()


def clean_text(text):
    text = text.replace("(cid:127)", "•")
    text = re.sub(r"\s+", " ", text)
    return text.strip()


def find_skills(text):
    text = text.lower()
    found = set()
    for term, canonical in LOOKUP.items():
        pattern = r"(?<![a-z0-9])" + re.escape(term) + r"(?![a-z0-9])"
        if re.search(pattern, text):
            found.add(canonical)
    return found


if __name__ == "__main__":
    raw = extract_text("samples/resume.pdf")
    print(sorted(find_skills(clean_text(raw))))
    print(sorted(find_skills("Built ML models using sklearn and ReactJS")))