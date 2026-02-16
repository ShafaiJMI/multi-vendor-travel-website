from rest_framework import serializers
from .models import Notification, UserNotificationPreference

class NotificationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Notification
        fields = [
            'id', 'notification_type', 'title', 'message',
            'is_read', 'related_id', 'created_at'
        ]
        read_only_fields = ['created_at']

class MarkReadSerializer(serializers.Serializer):
    ids = serializers.ListField(
        child=serializers.IntegerField(),
        required=True
    )

class UserNotificationPreferenceSerializer(serializers.ModelSerializer):
    class Meta:
        model = UserNotificationPreference
        fields = [
            'email_enabled', 'push_enabled',
            'in_app_enabled', 'digest_frequency'
        ]