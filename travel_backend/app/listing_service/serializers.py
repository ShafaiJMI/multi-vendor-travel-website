from rest_framework import serializers
from .models import Listing, ListingImage
from django.conf import settings

class ListingImageSerializer(serializers.ModelSerializer):
    class Meta:
        model = ListingImage
        fields = ['id', 'image', 'caption']

class ListingSerializer(serializers.ModelSerializer):
    images = ListingImageSerializer(many=True, read_only=True)
    vendor_email = serializers.EmailField(source='vendor.email', read_only=True)

    class Meta:
        model = Listing
        fields = [
            'id','vendor','vendor_email','title','short_desc','description','price','listing_type','location',
            'is_available','created_at','updated_at','view_count','average_rating','review_count','images'
            ]
        read_only_fields = ['vendor', 'created_at', 'updated_at']

    def validate(self, data):
        if 'price' in data and data['price'] < 0:
            raise serializers.ValidationError("Price cannot be negative.")
        return data