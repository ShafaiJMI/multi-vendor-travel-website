from django.urls import path
from .views import (
    LoginView, 
    RegisterView, 
    AdminOnlyView,
    VendorOnlyView,
    CustomTokenRefreshView,
    VerifyTokenView
)

urlpatterns = [
    path('login/', LoginView.as_view(), name='login'),
    path('register/', RegisterView.as_view(), name='register'),
    path('admin-only/', AdminOnlyView.as_view(), name='admin-only'),
    path('vendor-only/', VendorOnlyView.as_view(), name='vendor-only'),
    path('token/refresh/', CustomTokenRefreshView.as_view(), name='token_refresh'),
    path('token/verify/', VerifyTokenView.as_view(), name='token_verify'),
]