from django.db import models
from django.conf import settings
from django.core.validators import MinValueValidator, MaxValueValidator
from app.listing_service.models import Listing

class Review(models.Model):
    RATING_CHOICES = [
        (1, '1 - Poor'),
        (2, '2 - Fair'),
        (3, '3 - Good'),
        (4, '4 - Very Good'),
        (5, '5 - Excellent')
    ]

    customer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='reviews_given'
    )
    listing = models.ForeignKey(
        Listing,
        on_delete=models.CASCADE,
        related_name='reviews'
    )
    rating = models.PositiveSmallIntegerField(
        validators=[MinValueValidator(1), MaxValueValidator(5)]
    )
    comment = models.TextField(max_length=1000, blank=True)
    vendor_reply = models.TextField(max_length=1000, blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    class Meta:
        unique_together = ('customer', 'listing')  # One review per customer per listing
        ordering = ['-created_at']

    def __str__(self):
        return f"Review #{self.id} for {self.listing.title}"

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)
        self.listing.update_average_rating()  # Update listing's rating stats