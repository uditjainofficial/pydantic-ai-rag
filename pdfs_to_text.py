from pypdf import PdfReader
from backend.constants import DATA_PATH


# 🔹 Extract text from a single PDF file
def extract_text_from_pdf(path) -> str:
    # Initialize PDF reader
    reader = PdfReader(path)

    all_text = ""

    # Loop through each page in the PDF
    for page in reader.pages:
        text = page.extract_text()

        # Append text if extraction is successful
        if text:
            all_text += text + "\n"

    return all_text


# 🔹 Save extracted text into a .txt file
def export_text_to_txt(text, export_path):
    # Write text with UTF-8 encoding (important for special characters)
    with open(export_path, "w", encoding="utf-8") as file:
        file.write(text)


# 🔹 Entry point
if __name__ == "__main__":
    # Loop through all PDF files in data folder
    for pdf_path in DATA_PATH.glob("*.pdf"):

        # Extract text from PDF
        pdf_text = extract_text_from_pdf(pdf_path)

        # Debug: print processed file name
        print(f"Processed: {pdf_path.name}")

        # Convert filename to lowercase and change extension to .txt
        filename = f"{pdf_path.stem.casefold()}.txt"

        # Save extracted text in same data folder
        export_text_to_txt(pdf_text, DATA_PATH / filename)