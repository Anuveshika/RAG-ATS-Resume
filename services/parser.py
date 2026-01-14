import PyPDF2
import docx
import re
from fastapi import UploadFile

def extract_text(file: UploadFile) -> str:
    if file.filename.lower().endswith(".pdf"):
        reader = PyPDF2.PdfReader(file.file)
        return "\n".join(p.extract_text() or "" for p in reader.pages)

    if file.filename.lower().endswith(".docx"):
        doc = docx.Document(file.file)
        return "\n".join(p.text for p in doc.paragraphs)

    raise ValueError("Unsupported file type")

def parse_resume_sections(text: str) -> dict:
    text = text.lower()

    sections = {
        "skills": "",
        "experience": "",
        "research": "",
        "education": ""
    }

    patterns = {
        "skills": r"(skills|technical skills)(.*?)(experience|work experience|projects|research|education|$)",
        "experience": r"(experience|work experience)(.*?)(projects|research|education|$)",
        "research": r"(projects|research|thesis)(.*?)(education|$)",
        "education": r"(education)(.*)"
    }

    for key, pattern in patterns.items():
        match = re.search(pattern, text, re.DOTALL)
        if match:
            sections[key] = match.group(2).strip()

    return sections

def extract_experience_bullets(experience_text: str):
    lines = [l.strip() for l in experience_text.split("\n") if l.strip()]
    bullets = []

    for line in lines:
        if re.search(r"\b(19|20)\d{2}\b", line):
            continue
        if "|" in line and len(line.split()) < 10:
            continue
        if len(line.split()) < 6:
            continue
        bullets.append(line)

    return bullets
