# modules/pdf_utils.py
import fitz  # PyMuPDF

def extract_text_from_pdf(pdf_file):
    """
    Extracts text from an uploaded PDF file.
    pdf_file: A file-like object (e.g., Streamlit uploader)
    Returns: string with all text from the PDF
    """
    text = ""
    try:
        # Open PDF
        with fitz.open(stream=pdf_file.read(), filetype="pdf") as doc:
            for page in doc:
                page_text = page.get_text()
                if page_text.strip():  # Only add non-empty text
                    text += page_text

        if not text.strip():
            return "No extractable text found (PDF might be scanned or image-based)."

    except Exception as e:
        return f"Error reading PDF: {e}"

    return text.strip()
