from rag.retriever import retrieve
from rag.prompt_template import build_prompt
from rag.generator import generate_answer

MAX_CONTEXT_CHARS = 1500


def normalize_score(score):
    if isinstance(score, (list, tuple)):
        if not score:
            return 0.0
        score = score[0]

    try:
        return max(0.0, min(1.0, 1 / (1 + float(score))))
    except Exception:
        return 0.0


def rag_answer(question, vector_manager):
    results = retrieve(question, vector_manager)

    # ✅ FIX 1: No retrieval → no answer
    if not results:
        return {
            "answer": "I could not find relevant information in the indexed content.",
            "sources": [],
            "confidence": 0.0
        }

    context = ""
    sources = set()
    confidences = []

    for score, doc in results:
        text = doc.get("text", "")

        # ✅ FIX 2: Skip weak chunks
        if len(text.split()) < 15:
            continue

        context += text + " "
        sources.add(doc["url"])
        confidences.append(normalize_score(score))

    context = context[:MAX_CONTEXT_CHARS]

    prompt = build_prompt(context, question)
    answer = generate_answer(prompt)

    # ✅ FIX 3: Prevent garbage answers
    if len(answer.split()) < 5:
        answer = "I could not find a clear explanation in the provided content."

    # ✅ FIX 4: Proper confidence
    if confidences:
        confidence = round(sum(confidences) / len(confidences), 2)
    else:
        confidence = 0.0

    if "could not find" in answer.lower():
        confidence = 0.0

    return {
        "answer": answer,
        "sources": list(sources),
        "confidence": confidence
    }
