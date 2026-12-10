# STEP 3: EMBED - turn every chunk into numbers so we can search it
from sklearn.feature_extraction.text import TfidfVectorizer
from load import load_pdf
from split import split_text


def create_embeddings(chunks):
    vectorizer = TfidfVectorizer(stop_words="english")
    vectors = vectorizer.fit_transform(chunks)
    return vectorizer, vectors


if __name__ == "__main__":
    text = load_pdf("data/The_Bhagavad_Gita.pdf")
    chunks = split_text(text)
    vectorizer, vectors = create_embeddings(chunks)
    print("Embedding shape:", vectors.shape)
