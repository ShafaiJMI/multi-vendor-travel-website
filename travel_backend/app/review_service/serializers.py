from rest_framework import serializers
from .models import Review
from app.listing_service.models import Listing
from django.utils import timezone

class ReviewSerializer(serializers.ModelSerializer):
    customer_name = serializers.CharField(source='customer.get_full_name', read_only=True)
    listing_title = serializers.CharField(source='listing.title', read_only=True)

    class Meta:
        model = Review
        fields = [
            'id', 'customer', 'customer_name', 'listing', 'listing_title',
            'rating', 'comment', 'vendor_reply', 'created_at', 'updated_at'
        ]
        read_only_fields = ['customer', 'created_at', 'updated_at']

    def validate(self, data):
        # Prevent customers from reviewing listings they haven't booked
        if not self.context['request'].user.bookings_as_customer.filter(
            listing=data['listing'],
            status='COMPLETED'
        ).exists():
            raise serializers.ValidationError(
                "You must complete a booking before reviewing this listing."
            )
        return data