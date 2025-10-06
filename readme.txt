**Search Engine App**

This Search Engine App is a Django-based application designed to allow users to upload documents in various formats (PDF, HTML, DOCX, TXT) and perform search queries within those documents. It includes features such as document upload, text extraction, search functionality, and highlighting of search terms within the document content.

*Index*

Features
Requirements
How to Run
Usage
Project Directory Structure
MongoDB Connection
Adding Templates
User Interface
Thank You

*Features*
The Search Engine App offers the following features:

Document upload in various formats (PDF, HTML, DOCX, TXT).
Text extraction from uploaded documents.
Search functionality to search within document contents.
Highlighting of search terms within the document content.
Real-time indexing and searching capabilities.

*Requirements*
To run this project, you need the following tools:

Python 3
Django 3
MongoDB for Database
PyPDF2 library (for PDF text extraction)
python-docx library (for DOCX text extraction)
BeautifulSoup library (for HTML text extraction)
nltk library (for text preprocessing)
Re(for regular expression support)

*How to Run*
Navigate to the project directory:
cd search_engine_project

Install the required dependencies:
pip install -r requirements.txt

Set up MongoDB connection in search.py and indexer.py files.
For Migration make sure to run these commands:

python manage.py makemigrations
python manage.py migrate

Run the Django development server:
python manage.py runserver

Access the application in your web browser at http://localhost:8000.

*Usage*
Upload documents using the provided interface.
Perform search queries to search within document contents.
View search results with highlighted search terms.
Manage documents and search functionality through the user-friendly interface.

*Project Directory Structure*
The project directory structure is as follows:

search_engine_project/
├── search_engine/
│   ├── management/
│   │   └── commands/
│   │       └── index_pdfs.py
│   ├── migrations/
│   ├── static/
│   ├── templates/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── indexer.py
│   ├── models.py
│   ├── search.py
│   ├── tests.py
│   ├── urls.py  # Application-level URLs
│   └── views.py
├── search_engine_project/
│   ├── __init__.py
│   ├── settings.py  # Project-level settings
│   ├── urls.py      # Project-level URLs
│   └── wsgi.py
├── manage.py
└── README.md

*MongoDB Connection*
For MongoDB connection we used MONGODB atlas you can use MongoDB compass
To connect to MongoDB, update the connection string in the search.py, indexer.py and settings.py files. Replace the connection string with your MongoDB connection URL.


*Adding Templates*
make sure to place all html files for project in templates folder

*User Interface*
The application provides a user-friendly interface for document upload, search, and management. You can access it by visiting http://localhost:8000 in your web browser.

*Thank You*
Thank you for using the Search Engine App. If you have any questions or feedback, feel free to reach out.