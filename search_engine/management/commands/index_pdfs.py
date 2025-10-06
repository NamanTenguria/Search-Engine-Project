from django.core.management.base import BaseCommand
from search_engine.models import Document
from search_engine.indexer import index_document

class Command(BaseCommand):
    help = 'Indexes documents'

    def handle(self, *args, **options):
        documents = Document.objects.all()

        for document in documents:
            if document.extracted_content:
                self.stdout.write(f'Indexing text from document {document.id}...')
                index_document(document.extracted_content)
                self.stdout.write(self.style.SUCCESS('Indexing complete'))
            else:
                self.stdout.write(self.style.WARNING(f'Skipping document {document.id}: Empty content'))
