from rest_framework import generics, permissions, status
from rest_framework.response import Response
from .models import Conversation, Message
from .serializers import (
    ConversationSerializer,
    MessageSerializer,
    AssignConversationSerializer
)
from django.shortcuts import get_object_or_404
from django.contrib.auth import get_user_model

User = get_user_model()

class ConversationListView(generics.ListCreateAPIView):
    serializer_class = ConversationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role == 'CUSTOMER':
            return Conversation.objects.filter(customer=user)
        elif user.role == 'PARTNER':
            return Conversation.objects.filter(partner=user)
        elif user.role == 'ADMIN':
            return Conversation.objects.all()
        return Conversation.objects.none()

    def perform_create(self, serializer):
        if self.request.user.role != 'CUSTOMER':
            return Response(
                {"error": "Only customers can create conversations"},
                status=status.HTTP_403_FORBIDDEN
            )
        serializer.save(customer=self.request.user)

class ConversationDetailView(generics.RetrieveUpdateAPIView):
    queryset = Conversation.objects.all()
    serializer_class = ConversationSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role == 'CUSTOMER':
            return Conversation.objects.filter(customer=user)
        elif user.role == 'PARTNER':
            return Conversation.objects.filter(partner=user)
        return Conversation.objects.filter(admin=user)

class MessageCreateView(generics.CreateAPIView):
    queryset = Message.objects.all()
    serializer_class = MessageSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        conversation = get_object_or_404(
            Conversation,
            pk=self.kwargs['conversation_id']
        )
        if self.request.user not in [conversation.customer, conversation.partner, conversation.admin]:
            return Response(
                {"error": "You are not part of this conversation"},
                status=status.HTTP_403_FORBIDDEN
            )
        serializer.save(
            conversation=conversation,
            sender=self.request.user
        )

class AssignConversationView(generics.UpdateAPIView):
    queryset = Conversation.objects.all()
    serializer_class = AssignConversationSerializer
    permission_classes = [permissions.IsAdminUser]

    def update(self, request, *args, **kwargs):
        conversation = self.get_object()
        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        partner = get_object_or_404(
            User,
            pk=serializer.validated_data['partner_id'],
            role='PARTNER'
        )

        conversation.partner = partner
        conversation.status = 'ASSIGNED'
        conversation.admin = request.user
        conversation.save()

        return Response(ConversationSerializer(conversation).data)