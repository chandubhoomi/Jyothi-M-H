from fastapi import FastAPI
from sentence_transformers import SentenceTransformer
import numpy as np

app = FastAPI()

model = SentenceTransformer("all-MiniLM-L6-v2")

resumes = [
    {"name": "Ravi", "text": "Python developer with machine learning"},
    {"name": "Anjali", "text": "Java backend developer"},
    {"name": "Kiran", "text": "React frontend developer"},
    {"name": "Sneha", "text": "Data scientist with NLP and AI"}
]

vectors = [model.encode(r["text"]) for r in resumes]

def cosine(a,b):
    return np.dot(a,b)/(np.linalg.norm(a)*np.linalg.norm(b))


@app.get("/")
def home():
    return {"message":"Endee AI Resume Search Project"}


@app.get("/search")
def search(q:str):

    q_vec = model.encode(q)

    scores = []

    for i,v in enumerate(vectors):
        s = cosine(q_vec,v)
        scores.append((s,resumes[i]))

    scores.sort(reverse=True)

    return scores[:2]
