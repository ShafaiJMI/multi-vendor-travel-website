from django.conf import settings
from .models import Notification
from channels.layers import get_channel_layer
from asgiref.sync import async_to_sync
import logging

logger = logging.getLogger(__name__)

def create_notification(user, notification_type, title, message, related_id=None):
    """Create and dispatch a notification to a user"""
    try:
        # Create database record
        notification = Notification.objects.create(
            user=user,
            notification_type=notification_type,
            title=title,
            message=message,
            related_id=related_id
        )

        # Send real-time update via WebSocket
        channel_layer = get_channel_layer()
        async_to_sync(channel_layer.group_send)(
            f'notifications_{user.id}',
            {
                'type': 'send_notification',
                'content': {
                    'id': notification.id,
                    'type': notification_type,
                    'title': title,
                    'message': message,
                    'related_id': related_id,
                    'created_at': notification.created_at.isoformat()
                }
            }
        )

        # Send email if enabled
        if user.notification_preferences.email_enabled:
            send_notification_email(user, title, message)

        return True
    except Exception as e:
        logger.error(f"Failed to create notification: {str(e)}")
        return False

def send_notification_email(user, subject, message):
    """Send email notification (implement with your email service)"""
    from django.core.mail import send_mail
    send_mail(
        subject,
        message,
        settings.DEFAULT_FROM_EMAIL,
        [user.email],
        fail_silently=True,
    )