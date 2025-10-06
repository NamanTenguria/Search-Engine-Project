#indexer.py
import fitz  # PyMuPDF library
from collections import Counter
import os
import pymongo

# Function to index text from a document
def index_document(content):
    # Tokenize the text
    tokens = content.split()

    # Create a frequency index
    freq_index = Counter(tokens)

    # Sort the index by frequency
    sorted_index = sorted(freq_index.items(), key=lambda x: x[1], reverse=True)

    # MongoDB connection via environment variables
    mongodb_uri = os.getenv("MONGODB_URI", "mongodb://localhost:27017")
    mongodb_db = os.getenv("MONGODB_DB", "searchengine")
    mongodb_collection = os.getenv("MONGODB_INDEX_COLLECTION", "index")

    client = pymongo.MongoClient(mongodb_uri)
    db = client[mongodb_db]
    collection = db[mongodb_collection]

    # Prepare documents for insertion into MongoDB
    documents = [{"word": word, "frequency": count} for word, count in sorted_index]

    # Insert documents into MongoDB
    collection.insert_many(documents)

    print("Data inserted into MongoDB successfully.")

# Main function
def main():
    pass  # This function is not used anymore

# Execute main function
if __name__ == "__main__":
    main()
