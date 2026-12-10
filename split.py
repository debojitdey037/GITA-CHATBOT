# STEP 2: SPLIT - cut the big text into small chunks
from langchain_text_splitters import RecursiveCharacterTextSplitter
from load import load_pdf


def split_text(text):
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50,
    )
    chunks = splitter.split_text(text)
    return chunks


if __name__ == "__main__":
    text = load_pdf("data/The_Bhagavad_Gita.pdf")
    chunks = split_text(text)
    print("Total chunks:", len(chunks))
    print(chunks[0])
