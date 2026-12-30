"""Week 5: the smallest RAG pipeline, with no libraries.

Word counts stand in for embeddings. Swap in a real embedding model and LLM later.
"""
import math
import re
from collections import Counter

DOCS = [
    "Q-learning is a value-based method that learns action values from experience.",
    "PPO is a policy gradient method that limits how far each update moves the policy.",
    "Retrieval-augmented generation adds retrieved documents to the model's prompt.",
]


def embed(text):
    return Counter(re.findall(r"[a-z]+", text.lower()))


def cosine(a, b):
    dot = sum(a[w] * b[w] for w in a)
    norm = math.sqrt(sum(v * v for v in a.values())) * math.sqrt(sum(v * v for v in b.values()))
    return dot / norm if norm else 0.0


INDEX = [(doc, embed(doc)) for doc in DOCS]


def retrieve(question, k=1):
    q = embed(question)
    return [doc for doc, vec in sorted(INDEX, key=lambda d: cosine(q, d[1]), reverse=True)[:k]]


question = "How does PPO update the policy?"
context = "\n".join(retrieve(question))
print(f"Answer using only this context:\n{context}\n\nQuestion: {question}")
