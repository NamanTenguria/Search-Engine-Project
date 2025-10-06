## Search Engine (Django)

A Django-based document search application. Upload PDFs, DOCX, TXT, and HTML, extract text, build a simple index, and search with highlighted results. Index data is stored in MongoDB via a custom indexer.

### Features
- Upload documents (PDF, DOCX, TXT, HTML)
- Extract and preprocess text
- Search with term highlighting
- Simple frequency index persisted in MongoDB
- Django admin and forms

### Tech Stack
- Django 4.x
- MongoDB (via Djongo for the default database and `pymongo` for indexing)
- PyMuPDF, PyPDF2, python-docx, BeautifulSoup, requests, NLTK

### Prerequisites
- Python 3.10+
- MongoDB (local or Atlas)
- Git

### Local Setup
1) Clone and enter the project directory:
```bash
git clone <your-repo-url>.git
cd search_engine_project
```

2) Create and activate a virtual environment (recommended):
```bash
python3 -m venv .venv
source .venv/bin/activate
```

3) Install dependencies:
```bash
pip install -r requirements.txt
```

4) Configure environment variables:
Create a `.env` file at the project root based on `.env.example`:
```bash
cp .env.example .env
```
Set the following values:
- `DJANGO_SECRET_KEY` – secret key for Django
- `MONGODB_URI` – MongoDB connection string (e.g., Atlas or local)

Note: The codebase currently includes a MongoDB URI in `search_engine/indexer.py`. For security, you should move it to an env var before deploying publicly.

5) Apply database migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

6) Run the development server:
```bash
python manage.py runserver
```
Visit `http://localhost:8000`.

### Indexing Documents
After uploading documents, build/update the index with the provided management command:
```bash
python manage.py index_pdfs
```
This command iterates over `Document` entries and sends extracted content to the MongoDB-backed indexer.

### Project Structure (excerpt)
```text
search_engine_project/
├── manage.py
├── search_engine/               # Django app
│   ├── management/commands/index_pdfs.py
│   ├── Templates/
│   ├── forms.py
│   ├── indexer.py
│   ├── models.py
│   ├── search.py
│   ├── urls.py
│   └── views.py
├── search_engine_project/       # Django project settings
│   ├── settings.py
│   └── urls.py
├── documents/                   # Local uploaded files (gitignored)
├── search_index/                # Index files (gitignored)
└── db.sqlite3                   # Local dev DB (gitignored)
```

### Configuration Notes
- Database is configured in `search_engine_project/settings.py` using `djongo` (MongoDB). Ensure a running MongoDB and valid credentials.
- The indexer in `search_engine/indexer.py` uses `pymongo` directly. Consider sourcing the MongoDB URI from `MONGODB_URI` env var and not committing secrets.
- A `WHOOSH_INDEX_DIR` path exists in `search_engine/settings.py`, but the project currently does not import Whoosh.

### Common Commands
```bash
# Start server
python manage.py runserver

# Create admin user
python manage.py createsuperuser

# Collect static (if/when configured)
python manage.py collectstatic --noinput
```

### Troubleshooting
- Djongo compatibility: Djongo typically requires `pymongo<4` (e.g. 3.12.x) and a specific `sqlparse` version. The provided `requirements.txt` pins compatible versions.
- If MongoDB SRV URIs are used, ensure `dnspython` is installed (included in requirements).
- macOS users: If `PyMuPDF` build fails, ensure Xcode Command Line Tools are installed: `xcode-select --install`.

### Security
- Do not commit real secrets. Use `.env` for local dev and a secret manager in production.
- Rotate any secrets already committed.

### License
This project is licensed under the MIT License. See `LICENSE`.


