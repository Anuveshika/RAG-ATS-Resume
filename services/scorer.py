from sklearn.feature_extraction.text import TfidfVectorizer
import numpy as np

from .utils import normalize_text
from .embeddings import embed_text

def extract_jd_keywords(jd_text, top_k=30):
    vectorizer = TfidfVectorizer(
        stop_words="english",
        ngram_range=(1, 3),
        max_features=top_k
    )
    X = vectorizer.fit_transform([jd_text])
    terms = vectorizer.get_feature_names_out()
    scores = X.toarray()[0]
    return dict(zip(terms, scores))

def semantic_match(keyword, resume_text, threshold=0.62):
    kw_emb = embed_text(keyword)
    res_emb = embed_text(resume_text)

    sim = np.dot(kw_emb, res_emb) / (
        np.linalg.norm(kw_emb) * np.linalg.norm(res_emb)
    )
    return sim >= threshold

def score_resume(jd_text: str, resume_sections: dict):
    resume_text = normalize_text(" ".join(resume_sections.values()))
    jd_text = normalize_text(jd_text)

    jd_keywords = extract_jd_keywords(jd_text)

    matched = []
    missing = []

    matched_weight = 0.0
    total_weight = sum(jd_keywords.values()) or 1.0

    for kw, weight in jd_keywords.items():
        if kw in resume_text:
            matched.append(kw)
            matched_weight += weight
        elif semantic_match(kw, resume_text):
            matched.append(f"{kw} (semantic)")
            matched_weight += weight * 0.95
        else:
            missing.append(kw)

    score = round((matched_weight / total_weight) * 100, 2)

    return {
        "overall_score": score,
        "matched_keywords": matched[:15],
        "missing_keywords": missing[:10],
        "explanation": {
            "literal_matches": [k for k in matched if "(semantic)" not in k],
            "semantic_matches": [k for k in matched if "(semantic)" in k],
            "top_missing": missing[:5]
        }
    }
