from django.db.models.signals import post_save
from django.dispatch import receiver
from booking_service.models import Booking
from messaging_service.models import Message
from .utils import create_notification

@receiver(post_save, sender=Booking)
def notify_booking_update(sender, instance, created, **kwargs):
    if created:
        create_notification(
            user=instance.customer,
            notification_type='BOOKING',
            title=f"Booking Confirmed #{instance.id}",
            message=f"Your booking for {instance.listing.title} is confirmed",
            related_id=str(instance.id)
        )
    elif instance.status == 'CANCELLED':
        create_notification(
            user=instance.customer,
            notification_type='BOOKING',
            title=f"Booking Cancelled #{instance.id}",
            message=f"Your booking for {instance.listing.title} has been cancelled",
            related_id=str(instance.id)
        )

@receiver(post_save, sender=Message)
def notify_new_message(sender, instance, created, **kwargs):
    if created:
        recipients = []
        if instance.sender == instance.conversation.customer:
            if instance.conversation.partner:
                recipients.append(instance.conversation.partner)
            if instance.conversation.admin:
                recipients.append(instance.conversation.admin)
        else:
            recipients.append(instance.conversation.customer)

        for user in recipients:
            create_notification(
                user=user,
                notification_type='MESSAGE',
                title=f"New message in {instance.conversation.subject}",
                message=instance.content[:100],
                related_id=str(instance.conversation.id)
            )