from pypdf import PdfReader

def load_pdf(path):
    reader = PdfReader(path)
    text = ""
    for page in reader.pages:
        text += page.extract_text()
    return text

if __name__ == "__main__":
    path = "/Users/suryanshasayth/Pgms/Python/Lectures/3rd_Dec/sample pdf/sample.pdf"
    text = load_pdf(path)
    print(text[:300])  # Print the first 300 characters of the extracted text