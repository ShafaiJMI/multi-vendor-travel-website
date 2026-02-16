from rest_framework import serializers
from .models import CustomerProfile, CustomerRequest
from app.booking_service.serializers import BookingSerializer

class CustomerProfileSerializer(serializers.ModelSerializer):
    email = serializers.EmailField(source='user.email', read_only=True)
    full_name = serializers.SerializerMethodField()

    class Meta:
        model = CustomerProfile
        fields = [
            'id', 'email', 'full_name', 'phone_number', 'address',
            'city', 'country', 'postal_code', 'profile_picture',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['created_at', 'updated_at']

    def get_full_name(self, obj):
        return f"{obj.user.first_name} {obj.user.last_name}"

class CustomerRequestSerializer(serializers.ModelSerializer):
    booking_details = BookingSerializer(source='booking', read_only=True)
    customer_email = serializers.EmailField(source='customer.email', read_only=True)

    class Meta:
        model = CustomerRequest
        fields = [
            'id', 'customer', 'customer_email', 'booking', 'booking_details',
            'request_type', 'message', 'status', 'created_at', 'updated_at'
        ]
        read_only_fields = ['customer', 'created_at', 'updated_at']

    def validate(self, data):
        if data.get('request_type') == 'REFUND' and not data.get('booking'):
            raise serializers.ValidationError(
                "Booking reference is required for refund requests."
            )
        return data