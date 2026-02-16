from django.db import models
from django.conf import settings
from django.utils import timezone

class Notification(models.Model):
    NOTIFICATION_TYPES = (
        ('BOOKING', 'Booking Update'),
        ('MESSAGE', 'New Message'),
        ('SUPPORT', 'Support Request'),
        ('SYSTEM', 'System Alert'),
    )

    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='notifications'
    )
    notification_type = models.CharField(max_length=10, choices=NOTIFICATION_TYPES)
    title = models.CharField(max_length=100)
    message = models.TextField()
    is_read = models.BooleanField(default=False)
    related_id = models.CharField(max_length=50, blank=True)  # ID of related object
    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-created_at']
        indexes = [
            models.Index(fields=['user', 'is_read']),
        ]

    def __str__(self):
        return f"{self.get_notification_type_display()} - {self.user.email}"

class UserNotificationPreference(models.Model):
    user = models.OneToOneField(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name='notification_preferences'
    )
    email_enabled = models.BooleanField(default=True)
    push_enabled = models.BooleanField(default=True)
    in_app_enabled = models.BooleanField(default=True)
    digest_frequency = models.CharField(
        max_length=10,
        choices=(('INSTANT', 'Instant'), ('DAILY', 'Daily'), ('WEEKLY', 'Weekly')),
        default='INSTANT'
    )

    def __str__(self):
        return f"Preferences for {self.user.email}"