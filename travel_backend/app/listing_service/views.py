from rest_framework import generics, permissions, status
from rest_framework.response import Response
from .models import Listing, ListingImage
from .serializers import ListingSerializer
from rest_framework.filters import SearchFilter
from django_filters.rest_framework import DjangoFilterBackend
from django.conf import settings
from django.db.models import Count
from rest_framework.pagination import PageNumberPagination

class ListingCreateView(generics.CreateAPIView):
    queryset = Listing.objects.all()
    serializer_class = ListingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def perform_create(self, serializer):
        if self.request.user.role != 'VENDOR':
            return Response(
                {"error": "Only vendors can create listings."},
                status=status.HTTP_403_FORBIDDEN
            )
        serializer.save(vendor=self.request.user)

class StandardResultsSetPagination(PageNumberPagination):
    page_size = 6
    page_size_query_param = 'limit'
    max_page_size = 100

class ListingListView(generics.ListAPIView):
    queryset = Listing.objects.filter(is_available=True)
    serializer_class = ListingSerializer
    pagination_class = StandardResultsSetPagination
    filter_backends = [DjangoFilterBackend, SearchFilter]
    filterset_fields = ['listing_type', 'location']
    search_fields = ['title', 'description']
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        queryset = super().get_queryset()
        
        # Handle search query
        search_query = self.request.query_params.get('search', None)
        if search_query:
            queryset = queryset.filter(
                Q(title__icontains=search_query) |
                Q(description__icontains=search_query)
            )
            
        return queryset

class CategoryLimitPagination(PageNumberPagination):
    page_size = 6
    page_size_query_param = 'page_size'
    max_page_size = 100

class ListingFeaturedView(generics.ListAPIView):
    serializer_class = ListingSerializer
    filter_backends = [DjangoFilterBackend]
    filterset_fields = ['listing_type', 'price', 'location']
    pagination_class = CategoryLimitPagination
    permission_classes = [permissions.AllowAny]

    def get_queryset(self):
        queryset = Listing.objects.filter(is_available=True)
        
        # Optional: Filter by category if provided
        listing_type = self.request.query_params.get('listing_type', None)
        if listing_type:
            queryset = queryset.filter(listing_type=listing_type)
            
        return queryset

    def list(self, request, *args, **kwargs):
        # Override to get all categories with their listings
        if request.query_params.get('group_by_category'):
            categories = Listing.objects.values('listing_type').annotate(
                count=Count('listing_type')
            ).order_by('listing_type')
            
            result = {}
            for category in categories:
                queryset = self.filter_queryset(
                    Listing.objects.filter(
                        is_available=True,
                        listing_type=category['listing_type']
                    )
                )
                page = self.paginate_queryset(queryset)
                if page is not None:
                    serializer = self.get_serializer(page, many=True)
                    result[category['listing_type']] = serializer.data
            
            return self.get_paginated_response(result)
            
        return super().list(request, *args, **kwargs)

class ListingDetailView(generics.RetrieveUpdateDestroyAPIView):
    queryset = Listing.objects.all()
    serializer_class = ListingSerializer
    permission_classes = [permissions.AllowAny]

    def perform_update(self, serializer):
        if serializer.instance.vendor != self.request.user:
            return Response(
                {"error": "You can only update your own listings."},
                status=status.HTTP_403_FORBIDDEN
            )
        serializer.save()

    def perform_destroy(self, instance):
        if instance.vendor != self.request.user:
            return Response(
                {"error": "You can only delete your own listings."},
                status=status.HTTP_403_FORBIDDEN
            )
        instance.delete()