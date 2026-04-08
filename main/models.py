from django.db import models
from django.utils import timezone

TRIP_CHOICES = [('international', 'International'), ('domestic', 'Domestic'), ('holiday', 'Holiday')]
JOURNEY_CHOICES = [('round-trip', 'Round Trip'), ('one-way', 'One Way'), ('multi-city', 'Multi-City')]
CLASS_CHOICES = [('economy', 'Economy'), ('business', 'Business'), ('first', 'First Class')]

class Booking(models.Model):
    trip_type = models.CharField(max_length=20, choices=TRIP_CHOICES)
    journey_type = models.CharField(max_length=20, choices=JOURNEY_CHOICES)
    passengers_adults = models.PositiveIntegerField(default=1)
    passengers_children = models.PositiveIntegerField(default=0)
    passengers_infants = models.PositiveIntegerField(default=0)
    travel_class = models.CharField(max_length=20, choices=CLASS_CHOICES)
    total_price = models.DecimalField(max_digits=10, decimal_places=2, default=0.00)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.trip_type} - {self.journey_type}"

class FlightLeg(models.Model):
    booking = models.ForeignKey(Booking, on_delete=models.CASCADE, related_name='legs')
    departure = models.CharField(max_length=100)
    destination = models.CharField(max_length=100)
    departure_date = models.DateField()
    return_date = models.DateField(blank=True, null=True)

    def __str__(self):
        return f"{self.departure} -> {self.destination} ({self.departure_date})"
        
class Package(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='packages/')
    location = models.CharField(max_length=100)
    duration = models.CharField(max_length=50)  # e.g., "5 days"
    country = models.IntegerField()
    price = models.DecimalField(max_digits=10, decimal_places=2)  # original price
    discount_percent = models.PositiveIntegerField(default=0)  # e.g., 20 means 20% off

    def __str__(self):
        return self.title

    @property
    def discounted_price(self):
        """Calculate the final price after discount"""
        if self.discount_percent > 0:
            return self.price - (self.price * self.discount_percent / 100)
        return self.price
        
class ContactMessage(models.Model):
    name = models.CharField(max_length=200)
    email = models.EmailField()
    phone = models.CharField(max_length=20, blank=True, null=True)
    project = models.CharField(max_length=200, blank=True, null=True)
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.name} - {self.subject}"

class Destination(models.Model):
    title = models.CharField(max_length=100)
    image = models.ImageField(upload_to='destinations/')
    cities_count = models.IntegerField(default=0)

    def __str__(self):
        return self.title

class TravelRequest(models.Model):
    destination = models.ForeignKey(Destination, on_delete=models.CASCADE)
    depart_date = models.DateField()
    return_date = models.DateField()
    duration = models.CharField(max_length=50)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.destination.name} ({self.depart_date} → {self.return_date})"

class Blog(models.Model):
    title = models.CharField(max_length=200)
    image = models.ImageField(upload_to='blogs/')
    author = models.CharField(max_length=100, default='Admin')
    category = models.CharField(max_length=100, default='Travel Tips')
    content = models.TextField(blank=True)
    created_at = models.DateField(default=timezone.now)

    def __str__(self):
        return self.title