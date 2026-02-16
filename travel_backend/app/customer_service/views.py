from rest_framework import generics, permissions, status
from rest_framework.response import Response
from .models import CustomerProfile, CustomerRequest
from app.booking_service.serializers import BookingSerializer
from .serializers import CustomerProfileSerializer, CustomerRequestSerializer
from django.shortcuts import get_object_or_404

class CustomerProfileView(generics.RetrieveUpdateAPIView):
    serializer_class = CustomerProfileSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_object(self):
        profile, created = CustomerProfile.objects.get_or_create(
            user=self.request.user
        )
        return profile

class CustomerBookingsView(generics.ListAPIView):
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return self.request.user.bookings_as_customer.all()

class CustomerRequestListView(generics.ListCreateAPIView):
    serializer_class = CustomerRequestSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return self.request.user.requests.all()

    def perform_create(self, serializer):
        serializer.save(customer=self.request.user)

class CustomerRequestDetailView(generics.RetrieveUpdateDestroyAPIView):
    serializer_class = CustomerRequestSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return self.request.user.requests.all()

    def perform_update(self, serializer):
        if serializer.instance.status == 'RESOLVED':
            return Response(
                {"error": "Resolved requests cannot be modified."},
                status=status.HTTP_400_BAD_REQUEST
            )
        serializer.save()