from docx import Document


def extract_docx_text(uploaded_file):
    """
    Extract text from an uploaded DOCX file.

    Parameters:
        uploaded_file: Streamlit UploadedFile object

    Returns:
        str: Extracted text
    """

    document = Document(uploaded_file)

    text = ""

    for paragraph in document.paragraphs:
        text += paragraph.text + "\n"

    return text