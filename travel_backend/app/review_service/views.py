from rest_framework import generics, permissions, status
from rest_framework.response import Response
from .models import Review
from .serializers import ReviewSerializer
from app.listing_service.models import Listing
from django.shortcuts import get_object_or_404

class ReviewCreateView(generics.CreateAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        listing = get_object_or_404(Listing, pk=self.request.data.get('listing'))
        serializer.save(
            customer=self.request.user,
            listing=listing
        )

class ReviewListView(generics.ListAPIView):
    serializer_class = ReviewSerializer

    def get_queryset(self):
        listing_id = self.request.query_params.get('listing_id')
        if listing_id:
            return Review.objects.filter(listing_id=listing_id)
        return Review.objects.none()

class ReviewDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    permission_classes = [permissions.IsAuthenticatedOrReadOnly]

    def perform_update(self, serializer):
        instance = self.get_object()
        user = self.request.user

        # Customers can update their own reviews
        if user == instance.customer:
            if 'vendor_reply' in serializer.validated_data:
                serializer.validated_data.pop('vendor_reply')
            serializer.save()

        # Vendors can only reply to reviews of their listings
        elif user == instance.listing.vendor and 'vendor_reply' in serializer.validated_data:
            serializer.save()
        
        else:
            return Response(
                {"error": "You don't have permission to perform this action."},
                status=status.HTTP_403_FORBIDDEN
            )

    def perform_destroy(self, instance):
        if self.request.user != instance.customer:
            return Response(
                {"error": "You can only delete your own reviews."},
                status=status.HTTP_403_FORBIDDEN
            )
        instance.delete()