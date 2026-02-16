from django.urls import path
from .views import (
    NotificationListView,
    UnreadNotificationCountView,
    MarkAsReadView,
    UserNotificationPreferenceView
    )

urlpatterns = [
    path('', NotificationListView.as_view(), name='notification-list'),
    path('unread-count/', UnreadNotificationCountView.as_view(), name='unread-count'),
    path('mark-read/', MarkAsReadView.as_view(), name='mark-read'),
    path('preferences/', UserNotificationPreferenceView.as_view(), name='notification-preferences'),
]