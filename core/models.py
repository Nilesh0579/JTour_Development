
from django.db import models
from django.contrib.auth.models import User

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
        ('Dams', 'Dams'),
        ('Hill Station', 'Hill Station')
    ]

    name = models.CharField(max_length=150)
    location = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(upload_to='Destination/')
    category = models.CharField(max_length=50,choices=CATEGORY_CHOICES)
    entry_fee = models.DecimalField(max_digits=8, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name
    
class DestinationImage(models.Model):
    destination = models.ForeignKey(
        Destination,
        on_delete=models.CASCADE,
        related_name='gallery_images'
    )
    image = models.ImageField(upload_to='Destination/Gallery/')

    def __str__(self):
        return f"{self.destination.name} - Gallery Image"

class Booking(models.Model):

    STATUS_CHOICES = [
        ('Pending', 'Pending'),
        ('Confirmed', 'Confirmed'),
        ('Cancelled', 'Cancelled'),
    ]

    user = models.ForeignKey(User, on_delete=models.CASCADE)
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE)
    booking_date = models.DateField()
    visitors = models.PositiveIntegerField()
    status = models.CharField(
        max_length=20,
        choices=STATUS_CHOICES,
        default='Pending'
    )
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.user.username} - {self.destination.name}"
