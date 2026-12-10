# MAIN FILE - run this:  python chat.py
from load import load_pdf
from split import split_text
from embed import create_embeddings
from retrieve import retrieve

PDF_PATH = "data/The_Bhagavad_Gita.pdf"


def main():
    print("Loading Gita... please wait")
    text = load_pdf(PDF_PATH)
    chunks = split_text(text)
    vectorizer, vectors = create_embeddings(chunks)
    print("Ready! Ask anything about the Gita. Type 'exit' to quit.\n")

    while True:
        question = input("You: ").strip()

        if question.lower() in ("exit", "quit"):
            print("Jai Shri Krishna!")
            break
        if question == "":
            continue

        answers = retrieve(question, chunks, vectorizer, vectors)

        if not answers:
            print("\nBot: Sorry, I could not find this in the Gita. Try other words.\n")
            continue

        print("\nBot: The Gita says:\n")
        for i, answer in enumerate(answers, start=1):
            print(f"{i}. {answer}\n")


if __name__ == "__main__":
    main()
