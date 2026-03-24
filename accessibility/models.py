from django.db import models

class ScanResult(models.Model):
    url = models.URLField()
    errors = models.IntegerField()
    warnings = models.IntegerField()
    score = models.IntegerField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.url