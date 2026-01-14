import re
from sklearn.feature_extraction.text import ENGLISH_STOP_WORDS

def normalize_text(text: str) -> str:
    text = text.lower()
    text = re.sub(r"[^a-z0-9\s]", " ", text)
    tokens = [
        t for t in text.split()
        if t not in ENGLISH_STOP_WORDS and len(t) > 2
    ]
    return " ".join(tokens)