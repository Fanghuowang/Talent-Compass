import pdfplumber
import json
import os
from sentence_transformers import SentenceTransformer

# Load embedding model once
embedder = SentenceTransformer('all-MiniLM-L6-v2')


def parse_pdf(file_path):
    """Extract text from PDF"""
    text = ""
    with pdfplumber.open(file_path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() or ""
    return text


def load_linkedin_mock(url):
    """Mock LinkedIn profile data from local JSON"""
    # Extract username from URL (last part)
    parts = url.rstrip('/').split('/')
    username = parts[-1] if parts[-1] else parts[-2]
    mock_path = f"linkedin_mocks/{username}.json"
    if os.path.exists(mock_path):
        with open(mock_path, 'r') as f:
            return json.load(f)
    else:
        # Fallback to generic
        return {
            "name": "Unknown",
            "headline": "Candidate",
            "skills": [],
            "experience": [],
            "summary": "No mock profile found."
        }


def compute_similarity(text1, text2):
    """Embedding cosine similarity"""
    emb1 = embedder.encode(text1)
    emb2 = embedder.encode(text2)
    from numpy import dot
    from numpy.linalg import norm
    return dot(emb1, emb2) / (norm(emb1) * norm(emb2))


def load_alternative_roles():
    with open("alternative_roles.json", "r") as f:
        return json.load(f)["roles"]
