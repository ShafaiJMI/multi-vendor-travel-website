from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator

class Listing(models.Model):
    LISTING_TYPES = (
        ('accomodation', 'Accomodation'),
        ('tour', 'Tour'),
        ('travel guides', 'Travel Guides'),
        ('other services','Other Services'),
    )

    vendor = models.ForeignKey(settings.AUTH_USER_MODEL, on_delete=models.CASCADE, related_name='listings')
    title = models.CharField(max_length=255)
    short_desc = models.CharField(max_length=255)
    description = models.TextField()
    price = models.DecimalField(max_digits=10, decimal_places=2, validators=[MinValueValidator(0)])
    listing_type = models.CharField(max_length=20, choices=LISTING_TYPES)
    location = models.CharField(max_length=255)
    is_available = models.BooleanField(default=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    view_count = models.PositiveIntegerField(default=0)
    average_rating = models.DecimalField(max_digits=2, decimal_places=1, default=0)
    review_count = models.PositiveIntegerField(default=0)

    
    def update_average_rating(self):
        from django.db.models import Avg
        result = self.reviews.aggregate(average=Avg('rating'))
        self.average_rating = result['average'] or 0
        self.review_count = self.reviews.count()
        self.save(update_fields=['average_rating', 'review_count'])

    def __str__(self):
        return f"{self.title} ({self.listing_type})"

class ListingImage(models.Model):
    listing = models.ForeignKey(Listing, on_delete=models.CASCADE, related_name='images')
    image = models.ImageField(upload_to='listings/')
    caption = models.CharField(max_length=100, blank=True)

    def __str__(self):
        return f"Image for {self.listing.title}"