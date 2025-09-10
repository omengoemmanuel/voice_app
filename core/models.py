from django.db import models


# Create your models here.
class AudioFile(models.Model):
    original = models.FileField(upload_to='uploads/')
    processed = models.FileField(upload_to='processed/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
