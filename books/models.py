from django.db import models



class CoverType(models.TextChoices):
    HARD = "HARD", "Hard"
    SOFT = "SOFT", "Soft"

class Book(models.Model):
    title = models.CharField(max_length=128)
    author = models.CharField(max_length=128)
    cover = models.CharField(max_length=4, choices=CoverType, default=CoverType.SOFT)
    inventory = models.PositiveIntegerField()
    daily_fee = models.DecimalField(max_digits=10, decimal_places=2)

    def __str__(self):
        return f"{self.title} ({self.author})"