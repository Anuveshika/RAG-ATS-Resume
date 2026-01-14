from fastapi import FastAPI, UploadFile, Form
from fastapi.middleware.cors import CORSMiddleware

from services.parser import extract_text, parse_resume_sections, extract_experience_bullets
from services.scorer import score_resume
from services.llm_rag import find_weak_bullets, rewrite_bullets_with_rag
from services.llm_rag import rewrite_bullets_with_rag
from services.llm_rag import rewrite_bullets_fallback

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.post("/analyze")
async def analyze(jd: str = Form(...), resume: UploadFile = Form(...)):

    resume_text = extract_text(resume)
    resume_sections = parse_resume_sections(resume_text)

    score = score_resume(jd, resume_sections)

    bullets = extract_experience_bullets(resume_sections.get("experience", ""))
    weak_bullets = find_weak_bullets(bullets, jd)

    # Replace with your actual LLM client
    
    rewrites = rewrite_bullets_fallback(
    weak_bullets,
    score["missing_keywords"]
    )

    return {
        "score": score,
        "rewrite": {
            "rewritten_bullets": rewrites
        }
    }
