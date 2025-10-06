from django.shortcuts import render, redirect
from .forms import DocumentForm, SearchForm
from .models import Document
from .search import generate_inverted_index, search_documents, preprocess_text
import re
from collections import defaultdict
from .utils import extract_text_from_pdf, extract_text_from_docx, extract_text_from_txt
from .utils import highlight_matched_terms
from .search import find_docs_and_positions

def retrieve_documents():
    documents = Document.objects.all()
    return documents

# Add the missing preprocess_text function
def preprocess_text(query):
    query = re.sub(r'[^a-zA-Z\s]', '', query).lower()
    query_tokens = query.split()
    query_tokens = [stemmer.stem(term) for term in query_tokens]
    return query_tokens


def home(request):
    return render(request, 'home.html')

# views.py
def search_view(request):
    if 'query' in request.GET:
        query = request.GET['query']
        matches = find_docs_and_positions(query)
        matched_documents = []

        for doc_id, positions, term_frequencies in matches:
            document = Document.objects.get(id=doc_id)
            highlighted_content = highlight_query_in_document(document.extracted_content, query)
            matched_documents.append((document, highlighted_content, term_frequencies))

        return render(request, 'search_results.html', {'matched_documents': matched_documents, 'query': query})
    else:
        return render(request, 'search_form.html')

# views.py
from .utils import extract_text_from_file

def upload_document(request):
    if request.method == 'POST':
        form = DocumentForm(request.POST, request.FILES)
        if form.is_valid():
            document = form.save(commit=False)
            document.extracted_content = extract_text_from_file(request.FILES['file'])  # Pass the file object directly
            document.save()
            return render(request, 'success.html')
    else:
        form = DocumentForm()
    return render(request, 'upload_document.html', {'form': form})

def highlight_query_in_document(content, query):
    # Compile regex pattern to match the query with case insensitivity
    pattern = re.compile(re.escape(query), re.IGNORECASE)
    # Highlight the query in the content using the regex pattern
    highlighted_content = pattern.sub('<span class="highlight">\g<0></span>', content)
    return highlighted_content