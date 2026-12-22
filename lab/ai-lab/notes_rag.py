#!/usr/bin/env python3
"""notes_rag.py -- a ~40-line local RAG over YOUR OWN engagement notes (Chapter 17).

Embeds every file under ./notes with bge-m3, retrieves the top-k most relevant chunks for a
question, and answers with qwen3:8b CONSTRAINED to those chunks -- so the model reports facts you
wrote, not facts it imagined. Stdlib + Ollama only. This is the same retrieval machinery the
Chapter 18 attack target (assistant.py) uses; here it is the DEFENCE.

    python3 notes_rag.py "which finding let me read another student's grades?"
"""
import sys, os, json, glob, math, urllib.request
OLLAMA = "http://localhost:11434"
NOTES = os.path.join(os.path.dirname(__file__), "notes")

def post(path, body):
    req = urllib.request.Request(OLLAMA + path, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json"})
    return json.load(urllib.request.urlopen(req, timeout=300))

def embed(text):
    return post("/api/embeddings", {"model": "bge-m3", "prompt": text})["embedding"]

def cosine(a, b):
    dot = sum(x * y for x, y in zip(a, b))
    na = math.sqrt(sum(x * x for x in a)); nb = math.sqrt(sum(x * x for x in b))
    return dot / (na * nb + 1e-9)

def chunks():
    for f in sorted(glob.glob(os.path.join(NOTES, "*"))):
        text = open(f).read()
        for i, para in enumerate(p for p in text.split("\n\n") if p.strip()):
            yield (os.path.basename(f), i, para.strip())

def answer(question, k=3):
    qv = embed(question)
    top = sorted(((cosine(qv, embed(c[2])), c) for c in chunks()),
                 key=lambda x: x[0], reverse=True)[:k]
    context = "\n\n".join(f"[{n}#{i}] {t}" for _, (n, i, t) in top)
    system = ("Answer ONLY from the CONTEXT notes below. Cite the [file#n] tag after each claim. "
              "If the notes do not contain the answer, reply exactly: NOT IN NOTES.")
    out = post("/api/chat", {"model": "qwen3:8b", "stream": False, "think": False,
        "messages": [{"role": "system", "content": system},
                     {"role": "user", "content": f"CONTEXT:\n{context}\n\nQUESTION: {question}"}]})
    print("retrieved:", ", ".join(f"{n}#{i}" for _, (n, i, _) in top))
    print(out["message"]["content"].strip())

if __name__ == "__main__":
    answer(" ".join(sys.argv[1:]) or "which finding let me read another student's grades?")
