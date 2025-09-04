import PyPDF2
from docx import Document
from pathlib import Path
from typing import Optional

def extract_text_from_pdf(file_path: Path) -> str:
    """
    Extract text content from a PDF file.

    Args:
        file_path: Path to the PDF file

    Returns:
        Extracted text content

    Raises:
        Exception: If PDF processing fails
    """
    try:
        with open(file_path, 'rb') as file:
            pdf_reader = PyPDF2.PdfReader(file)

            text_content = ""
            for page in pdf_reader.pages:
                text_content += page.extract_text() + "\n"

            return text_content.strip()

    except Exception as e:
        raise Exception(f"Failed to extract text from PDF: {str(e)}")

def extract_text_from_docx(file_path: Path) -> str:
    """
    Extract text content from a Word document (.docx).

    Args:
        file_path: Path to the Word document

    Returns:
        Extracted text content

    Raises:
        Exception: If Word document processing fails
    """
    try:
        doc = Document(file_path)
        text_content = ""

        for paragraph in doc.paragraphs:
            if paragraph.text.strip():
                text_content += paragraph.text + "\n"

        # Also extract text from tables
        for table in doc.tables:
            for row in table.rows:
                for cell in row.cells:
                    if cell.text.strip():
                        text_content += cell.text + "\n"

        return text_content.strip()

    except Exception as e:
        raise Exception(f"Failed to extract text from Word document: {str(e)}")

def extract_text_from_file(file_path: Path) -> str:
    """
    Extract text content from a file (PDF or Word).

    Args:
        file_path: Path to the file

    Returns:
        Extracted text content

    Raises:
        Exception: If file processing fails
    """
    file_extension = file_path.suffix.lower()

    if file_extension == '.pdf':
        return extract_text_from_pdf(file_path)
    elif file_extension in ['.docx', '.doc']:
        return extract_text_from_docx(file_path)
    else:
        raise Exception(f"Unsupported file type: {file_extension}")

def get_document_type(filename: str, content: str) -> str:
    """
    Determine the type of academic document based on filename and content.

    Args:
        filename: Name of the uploaded file
        content: Extracted text content

    Returns:
        Document type: 'thesis', 'article', or 'proposal'
    """
    filename_lower = filename.lower()
    content_lower = content.lower()

    # Check filename for clues
    if 'thesis' in filename_lower or 'dissertation' in filename_lower:
        return 'thesis'
    elif 'proposal' in filename_lower:
        return 'proposal'
    elif 'article' in filename_lower or 'paper' in filename_lower:
        return 'article'

    # Check content for clues
    if 'abstract' in content_lower and ('chapter' in content_lower or 'methodology' in content_lower):
        return 'thesis'
    elif 'research proposal' in content_lower or 'proposed research' in content_lower:
        return 'proposal'
    else:
        return 'article'  # Default assumption