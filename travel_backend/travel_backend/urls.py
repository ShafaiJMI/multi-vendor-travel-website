from django.contrib import admin
from django.urls import path,include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/auth-service/',include('app.auth_service.urls')),
    path('api/booking-service/',include('app.booking_service.urls')),
    path('api/customer-service/',include('app.customer_service.urls')),
    path('api/listing-service/',include('app.listing_service.urls')),
    path('api/messaging-service/',include('app.messaging_service.urls')),
    path('api/notification-service/',include('app.notification_service.urls')),
    path('api/partner-service/',include('app.partner_service.urls')),
    path('api/payment-service/',include('app.payment_service.urls')),
    path('api/review-service/',include('app.review_service.urls')),
    path('api/user-service/',include('app.user_service.urls')),
]
