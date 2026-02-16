from rest_framework import generics, permissions, status
from rest_framework.response import Response
from .models import Notification, UserNotificationPreference
from .serializers import (
    NotificationSerializer,
    MarkReadSerializer,
    UserNotificationPreferenceSerializer
)
from django.shortcuts import get_object_or_404

class NotificationListView(generics.ListAPIView):
    serializer_class = NotificationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return self.request.user.notifications.all()

class UnreadNotificationCountView(generics.GenericAPIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        count = request.user.notifications.filter(is_read=False).count()
        return Response({'unread_count': count})

class MarkAsReadView(generics.GenericAPIView):
    permission_classes = [permissions.IsAuthenticated]
    serializer_class = MarkReadSerializer

    def post(self, request):
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        request.user.notifications.filter(
            id__in=serializer.validated_data['ids']
        ).update(is_read=True)

        return Response({'status': 'success'})

class UserNotificationPreferenceView(generics.RetrieveUpdateAPIView):
    serializer_class = UserNotificationPreferenceSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        obj, created = UserNotificationPreference.objects.get_or_create(
            user=self.request.user
        )
        return obj