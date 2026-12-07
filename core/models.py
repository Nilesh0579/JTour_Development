
from django.db import models


class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.subject}"


class Destination(models.Model):
    CATEGORY_CHOICES = [
        ('Waterfall', 'Waterfall'),
        ('Wildlife', 'Wildlife'),
        ('Temple', 'Temple'),
        ('Hill Station', 'Hill Station'),
        ('Historical', 'Historical'),
        ('Dams', 'Dams'),
    ]

    name = models.CharField(max_length=150)
    location = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='Destination/')
    category = models.CharField(
        max_length=50,
        choices=CATEGORY_CHOICES
    )
    entry_fee = models.DecimalField(max_digits=8, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
