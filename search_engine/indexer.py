#indexer.py
import fitz  # PyMuPDF library
from collections import Counter
import pymongo

# Function to index text from a document
def index_document(content):
    # Tokenize the text
    tokens = content.split()

    # Create a frequency index
    freq_index = Counter(tokens)

    # Sort the index by frequency
    sorted_index = sorted(freq_index.items(), key=lambda x: x[1], reverse=True)

    # MongoDB connection
    client = pymongo.MongoClient("mongodb+srv://oranawade:lkLavI3Ei4efqg2S@searchengine.qp7wwss.mongodb.net/")  # Change to your MongoDB connection string
    db = client["searchengine"]  # Change to your desired database name
    collection = db["index"]  # Change to your desired collection name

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
