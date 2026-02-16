from rest_framework import generics, permissions, status
from rest_framework.response import Response
from .models import Booking
from .serializers import BookingSerializer
from app.listing_service.models import Listing
from django.utils import timezone
from django.shortcuts import get_object_or_404

class BookingCreateView(generics.CreateAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        listing = get_object_or_404(Listing, pk=self.request.data.get('listing'))
        
        # Calculate total price
        days = (serializer.validated_data['end_date'] - serializer.validated_data['start_date']).days
        total_price = days * listing.price

        serializer.save(
            customer=self.request.user,
            vendor=listing.vendor,
            total_price=total_price
        )

class BookingListView(generics.ListAPIView):
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        user = self.request.user
        if user.role == 'CUSTOMER':
            return Booking.objects.filter(customer=user)
        elif user.role == 'VENDOR':
            return Booking.objects.filter(vendor=user)
        return Booking.objects.none()

class BookingDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Booking.objects.all()
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_update(self, serializer):
        booking = self.get_object()
        user = self.request.user

        # Only allow status updates by vendor
        if user == booking.vendor and 'status' in serializer.validated_data:
            serializer.save()
        else:
            return Response(
                {"error": "You can only update booking status if you're the vendor."},
                status=status.HTTP_403_FORBIDDEN
            )

    def perform_destroy(self, instance):
        user = self.request.user
        if user != instance.customer and user != instance.vendor:
            return Response(
                {"error": "You can only delete your own bookings."},
                status=status.HTTP_403_FORBIDDEN
            )
        instance.delete()