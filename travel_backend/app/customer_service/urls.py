from django.urls import path
from .views import (
    CustomerProfileView,
    CustomerBookingsView,
    CustomerRequestListView,
    CustomerRequestDetailView
)

urlpatterns = [
    path('profile/', CustomerProfileView.as_view(), name='customer-profile'),
    path('bookings/', CustomerBookingsView.as_view(), name='customer-bookings'),
    path('requests/', CustomerRequestListView.as_view(), name='customer-requests'),
    path('requests/<int:pk>/', CustomerRequestDetailView.as_view(), name='customer-request-detail'),
]