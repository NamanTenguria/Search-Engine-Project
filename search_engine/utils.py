from PyPDF2 import PdfReader
from docx import Document as DocxDocument
import os
import requests
from bs4 import BeautifulSoup
# utils.py
import re
from nltk.stem import PorterStemmer

stemmer = PorterStemmer()

def preprocess_text(document):
    document = re.sub(r'[^a-zA-Z\s]', '', document).lower()
    terms = document.split()
    terms = [stemmer.stem(term) for term in terms if term]  # Add condition to filter out empty terms
    return terms


def extract_text_from_pdf(file):
    reader = PdfReader(file)
    text = ''
    for page in reader.pages:
        text += page.extract_text()
    return text


def extract_text_from_docx(file_path):
    document = DocxDocument(file_path)
    paragraphs = []
    for paragraph in document.paragraphs:
        paragraphs.append(paragraph.text)
    return ' '.join(paragraphs)

def extract_text_from_txt(file_path):
    with open(file_path, 'r') as file:
        text = file.read()
    return text
    
def extract_text_from_file(file):
    if hasattr(file, 'name'):
        if file.name.endswith('.pdf'):
            return extract_text_from_pdf(file)
        elif file.name.endswith('.docx'):
            return extract_text_from_docx(file)
        elif file.name.endswith('.txt'):
            return extract_text_from_txt(file)
        elif file.name.endswith('.html'):
            return extract_text_from_html(file)
        else:
            raise ValueError("Unsupported file format")
    else:  # Assuming it's a URL
        return extract_text_from_url(file)

def extract_text_from_html(html_content):
    # If the input is an InMemoryUploadedFile object, read its content
    if hasattr(html_content, 'read'):
        html_content = html_content.read().decode('utf-8')
        
    # Use BeautifulSoup to parse HTML content
    soup = BeautifulSoup(html_content, 'html.parser')

    # Extract text from HTML using BeautifulSoup
    text = soup.get_text()

    # Remove extra whitespace and newlines
    text = re.sub(r'\s+', ' ', text).strip()

    return text

def highlight_matched_terms(content, matched_terms):
    for term, _ in matched_terms.items():
        # Use regular expression to find and replace the matched term with highlighted version
        content = re.sub(r'\b({})\b'.format(re.escape(term)), r'<span class="highlight">\1</span>', content, flags=re.IGNORECASE)
    return content