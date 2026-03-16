# AI Resume Semantic Search using Endee

## Overview
This project demonstrates a semantic search system using vector embeddings and Endee vector database.

## Use Case
Users can search resumes using natural language.

Example:
Query: Machine Learning Engineer
Result: Python ML Developer

## Tech Stack
Python
FastAPI
Sentence Transformers
Endee Vector Database

## Setup

pip install -r requirements.txt

Run:

uvicorn app:app --reload

Open browser:

http://127.0.0.1:8000/search?q=python
