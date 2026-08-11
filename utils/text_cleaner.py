import re


def clean_text(text):
    """
    Clean extracted resume text.
    """

    # Replace multiple spaces with a single space
    text = re.sub(r"[ \t]+", " ", text)

    # Replace multiple blank lines with a single newline
    text = re.sub(r"\n\s*\n", "\n", text)

    # Remove leading/trailing whitespace
    text = text.strip()

    return text