from django.urls import path
from .views import (
    ConversationListView,
    ConversationDetailView,
    MessageCreateView,
    AssignConversationView
)

urlpatterns = [
    path('conversations/', ConversationListView.as_view(), name='conversation-list'),
    path('conversations/<int:pk>/', ConversationDetailView.as_view(), name='conversation-detail'),
    path('conversations/<int:conversation_id>/messages/', MessageCreateView.as_view(), name='message-create'),
    path('conversations/<int:pk>/assign/', AssignConversationView.as_view(), name='assign-conversation'),
]