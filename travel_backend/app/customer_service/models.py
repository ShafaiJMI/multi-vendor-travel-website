from django.db import models
from django.conf import settings
from app.booking_service.models import Booking

class CustomerProfile(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='customer_profile'
    )
    phone_number = models.CharField(max_length=20, blank=True)
    address = models.TextField(blank=True)
    city = models.CharField(max_length=100, blank=True)
    country = models.CharField(max_length=100, blank=True)
    postal_code = models.CharField(max_length=20, blank=True)
    profile_picture = models.ImageField(
        upload_to='customer_profiles/',
        blank=True,
        null=True
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"Profile of {self.user.email}"

class CustomerRequest(models.Model):
    REQUEST_TYPES = (
        ('REFUND', 'Refund Request'),
        ('SUPPORT', 'Support Request'),
        ('MODIFICATION', 'Booking Modification'),
    )
    
    customer = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='requests'
    )
    booking = models.ForeignKey(
        Booking,
        on_delete=models.SET_NULL,
        null=True,
        blank=True
    )
    request_type = models.CharField(max_length=20, choices=REQUEST_TYPES)
    message = models.TextField()
    status = models.CharField(
        max_length=20,
        default='PENDING',
        choices=(
            ('PENDING', 'Pending'),
            ('IN_PROGRESS', 'In Progress'),
            ('RESOLVED', 'Resolved'),
        )
    )
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return f"{self.get_request_type_display()} - {self.customer.email}"