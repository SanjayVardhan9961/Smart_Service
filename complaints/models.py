

from django.db import models


class Complaint(models.Model):
    text      = models.TextField()
    sentiment = models.CharField(max_length=20)    # set by NLP, not the user
    filed_at  = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"Complaint [{self.sentiment}] — {self.text[:40]}"
