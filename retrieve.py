# STEP 4: RETRIEVE - find the chunks that match the question
from sklearn.metrics.pairwise import cosine_similarity


def retrieve(question, chunks, vectorizer, vectors, top_k=3):
    question_vector = vectorizer.transform([question])
    scores = cosine_similarity(question_vector, vectors)[0]

    best_ids = scores.argsort()[::-1][:top_k]

    results = []
    for i in best_ids:
        if scores[i] > 0:
            results.append(chunks[i])
    return results
