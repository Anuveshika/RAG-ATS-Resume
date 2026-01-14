from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.exceptions import NotFittedError
import numpy as np
from sentence_transformers import SentenceTransformer

#Fit the vectorizer ONCE
#Transform all chunks using the SAME vector space

vectorizer = TfidfVectorizer(stop_words="english")

def fit_embeddings(corpus: list[str]):
    return vectorizer.fit_transform(corpus).toarray()

def embed_query(text: str):
    try:
        return vectorizer.transform([text]).toarray()[0]
    except NotFittedError:
        raise RuntimeError(
            "Vectorizer not fitted. Call fit_embeddings() before embed_query()."
        )
# Load once (important for performance)
_model = SentenceTransformer("all-MiniLM-L6-v2")

def embed_text(text: str) -> np.ndarray:
    """
    Generate embedding for a single text string.
    Used by ATS scoring and RAG bullet selection.
    """
    if not text or not text.strip():
        # Return zero vector to avoid crashes
        return np.zeros(_model.get_sentence_embedding_dimension())

    return _model.encode(text, normalize_embeddings=True)