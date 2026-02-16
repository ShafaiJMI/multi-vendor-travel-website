from rest_framework import serializers
from .models import Booking
from app.listing_service.models import Listing
from django.utils import timezone

class BookingSerializer(serializers.ModelSerializer):
    listing_title = serializers.CharField(source='listing.title', read_only=True)
    customer_email = serializers.EmailField(source='customer.email', read_only=True)

    class Meta:
        model = Booking
        fields = [
            'id', 'customer', 'customer_email', 'vendor', 'listing', 'listing_title',
            'start_date', 'end_date', 'total_price', 'status', 'payment_id',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['customer', 'vendor', 'total_price', 'status', 'payment_id']

    def validate(self, data):
        # Check date conflicts
        if Booking.objects.filter(
            listing=data['listing'],
            start_date__lt=data['end_date'],
            end_date__gt=data['start_date'],
            status__in=['CONFIRMED', 'PENDING']
        ).exists():
            raise serializers.ValidationError("These dates are already booked.")

        # Check dates are in future
        if data['start_date'] < timezone.now().date():
            raise serializers.ValidationError("Start date must be in the future.")

        return data