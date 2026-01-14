import numpy as np
from .embeddings import embed_text
from .parser import extract_experience_bullets

def find_weak_bullets(bullets, jd_text, threshold=0.65):
    jd_emb = embed_text(jd_text)
    weak = []

    for b in bullets:
        b_emb = embed_text(b)
        sim = np.dot(jd_emb, b_emb) / (
            np.linalg.norm(jd_emb) * np.linalg.norm(b_emb)
        )
        if sim < threshold:
            weak.append((b, sim))

    return weak

def rewrite_bullets_with_rag(weak_bullets, missing_skills, llm_client):
    rewrites = []

    for bullet, sim in weak_bullets[:3]:
        skills_context = ", ".join(missing_skills[:3])

        prompt = f"""
Job Description Keywords:
{skills_context}

Rewrite the resume bullet below to better align with the role.
Preserve facts, metrics, and seniority.
Do NOT fabricate experience.

Resume Bullet:
{bullet}
"""

        rewritten = llm_client.generate(prompt)

        rewrites.append({
            "before": bullet,
            "after": rewritten.strip(),
            "reason": "Low semantic alignment; rewritten using missing JD skills"
        })

    return rewrites

def rewrite_bullets_fallback(weak_bullets, missing_skills):
    """
    Deterministic fallback rewrite when no LLM client is configured.
    """
    rewrites = []

    for bullet, sim in weak_bullets[:3]:
        skills = ", ".join(missing_skills[:3])

        after = (
            f"{bullet} leveraging {skills} to design scalable, "
            f"production-ready AI and data systems aligned with enterprise architecture."
        )

        rewrites.append({
            "before": bullet,
            "after": after,
            "reason": "Fallback rewrite using missing JD skills (LLM disabled)"
        })

    return rewrites