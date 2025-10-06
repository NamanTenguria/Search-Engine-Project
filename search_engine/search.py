import re
from collections import defaultdict, Counter
from .utils import extract_text_from_pdf, extract_text_from_docx, extract_text_from_txt
import pymongo
from nltk.stem import PorterStemmer
from .utils import preprocess_text
from .models import Document

stemmer = PorterStemmer()

def preprocess_text(document):
    document = re.sub(r'[^a-zA-Z\s]', '', document).lower()
    terms = document.split()
    terms = [stemmer.stem(term) for term in terms]
    return terms

def generate_inverted_index(documents):
    inverted_index = defaultdict(lambda: defaultdict(int))

    for doc_id, document in enumerate(documents):
        content = document.extracted_content
        terms = preprocess_text(content)

        for term in terms:
            inverted_index[term][doc_id] += 1

    return inverted_index   

def find_docs_and_positions(query):
    documents = Document.objects.all()
    matches = []

    for document in documents:
        content = document.extracted_content
        preprocessed_content = preprocess_text(content)
        preprocessed_query = preprocess_text(query)

        positions = []
        term_frequencies = {}

        for term in preprocessed_query:
            term_positions = [i for i, word in enumerate(preprocessed_content) if word == term]
            if term_positions:
                positions.extend(term_positions)
                term_frequencies[term] = len(term_positions)

        if positions:
            matches.append((document.id, positions, term_frequencies))

    return matches


def search_documents(inverted_index, query):
    total_frequency = 0

    query_terms = preprocess_text(query)
    for term in query_terms:
        if term in inverted_index:
            total_frequency += sum(inverted_index[term].values())

    return total_frequency




def save_postings_mongodb(index):
    client = pymongo.MongoClient("mongodb+srv://oranawade:lkLavI3Ei4efqg2S@searchengine.qp7wwss.mongodb.net/")
    db = client["searchengine"]
    collection = db["document"]

    documents = [{"word": word, "frequency": count} for word, count in index.items()]

    if documents:  # Check if the list of documents is not empty
        collection.insert_many(documents)
        print("Data inserted into MongoDB successfully.")
    else:
        print("No documents to insert.")