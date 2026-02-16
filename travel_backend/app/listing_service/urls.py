from django.urls import path
from .views import ListingCreateView, ListingListView, ListingFeaturedView, ListingDetailView

urlpatterns = [
    path('', ListingListView.as_view(), name='listing-list'),
    path('featured/', ListingFeaturedView.as_view(), name='featured-listing'),
    path('create/', ListingCreateView.as_view(), name='listing-create'),
    path('detail/<int:pk>/', ListingDetailView.as_view(), name='listing-detail'),
]