# RAG ATS Resume Review System

## 📌 Project Overview

This project implements a **RAG-based ATS (Applicant Tracking System) Resume Review Engine** that evaluates resumes against job descriptions using **semantic similarity and optional LLM reasoning**.

Unlike traditional ATS tools that rely on keyword matching, this system focuses on **contextual understanding** of skills, experience, and role requirements.

The project is intentionally **lightweight and modular**, making it suitable for extension into a production-grade AI resume screening platform.

---

## 🧠 Core Idea

**Retrieval-Augmented Generation (RAG)** is used to:

1. Parse and understand resume content
2. Convert text into embeddings
3. Retrieve relevant resume sections for a given job description
4. (Optionally) use an LLM to reason and score the match

---

## 🏗️ High-Level Architecture

<img width="3580" height="2070" alt="image" src="https://github.com/user-attachments/assets/bedc2e9f-988e-40f6-bdcf-0be805f70915" />

---

## Project Structure

```
RAG_ATS_RESUME/
│── mvp.py              # Main FastAPI / orchestration entry point
│── index.html          # Frontend UI
│── script.js           # Frontend interaction logic
│
├── services/
│   ├── parser.py       # Resume parsing (PDF/DOC/TXT → text)
│   ├── embeddings.py   # Embedding generation (local / API-optional)
│   ├── llm_rag.py      # LLM-based reasoning (optional)
│   ├── scorer.py       # ATS scoring logic
│   └── utils.py        # Common helper utilities
```

---

## Component Explanation

### `mvp.py`

Acts as the **application entry point and controller**. It handles:

* Request handling (resume + JD)
* Calling parsing, embedding, and scoring services
* Returning ATS score and insights to the frontend

---

### `services/parser.py`

Responsible for extracting clean, normalized text from resumes in formats such as PDF or DOCX.

---

### `services/embeddings.py`

Generates vector representations of text.

* By default, the logic can run **without any API key**
* Designed to support external providers (OpenAI / HuggingFace) if enabled

---

### `services/llm_rag.py` (Optional)

Performs **LLM-based reasoning** over resume and job description content.

* Used for qualitative insights and explanation
* Can be disabled entirely

---

### `services/scorer.py`

Calculates an **ATS-style score** using:

* Semantic similarity
* Weighted matching logic
* Optional LLM output

---

### Frontend (`index.html`, `script.js`)

Provides a simple web interface that:

* Uploads resume and job description
* Sends requests to the backend
* Displays ATS score and insights

---

## API Key Usage (Optional)

This project **does NOT require an API key by default**.

API keys are only needed if you:

* Enable OpenAI / HuggingFace embeddings
* Enable LLM-based scoring in `llm_rag.py`

### Optional `.env` file

```
OPENAI_API_KEY=your_api_key_here
```

Ensure `.env` is added to `.gitignore`.

---

## How to Run

```bash
pip install -r requirements.txt
python mvp.py
```

Then open `index.html` in your browser.

---

## Design Decisions

* **No external database** → easier setup, faster iteration
* **In-memory similarity** → suitable for single-resume evaluation
* **LLM-agnostic architecture** → avoids vendor lock-in
* **Separation of concerns** → parsing, embeddings, scoring are isolated

---

## Limitations (Current)

* Not suitable for large-scale resume batches
* In-memory embeddings are not persisted
* No authentication or rate limiting

---

## Future Improvements

### Architecture

* Introduce FAISS / Chroma for persistent vector storage
* Add async processing and caching
* Support batch resume evaluation

### AI Enhancements

* Skill-gap detection
* Resume improvement suggestions
* Explainable scoring per skill / section

### Product Enhancements

* Resume ranking across candidates
* Multi-job comparison
* Bias and fairness checks

### Deployment

* Docker support
* Cloud deployment (AWS / GCP / Azure)
* CI/CD pipeline integration

---
