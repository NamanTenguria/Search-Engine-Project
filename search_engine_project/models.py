from django.db import models

class Document(models.Model):
    content = models.TextField()

class PositionalIndex(models.Model):
    term = models.CharField(max_length=100)
    documents = models.JSONField()
