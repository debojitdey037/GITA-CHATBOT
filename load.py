# STEP 1: LOAD - read the text from the PDF
from pypdf import PdfReader


def load_pdf(path):
    reader = PdfReader(path)
    text = ""
    for page in reader.pages:
        page_text = page.extract_text()
        if page_text:
            text += page_text + "\n"

    # remove extra spaces and blank lines
    text = " ".join(text.split())
    return text


if __name__ == "__main__":
    text = load_pdf("data/The_Bhagavad_Gita.pdf")
    print("Total characters:", len(text))
    print(text[:300])
