from rest_framework import generics, permissions
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework_simplejwt.views import TokenObtainPairView
from rest_framework_simplejwt.tokens import RefreshToken
from rest_framework_simplejwt.views import TokenRefreshView
from .serializers import CustomTokenObtainPairSerializer, UserSerializer
from .models import User

class LoginView(TokenObtainPairView):
    serializer_class = CustomTokenObtainPairSerializer

class RegisterView(generics.CreateAPIView):
    queryset = User.objects.all()
    serializer_class = UserSerializer
    permission_classes = [permissions.AllowAny]

class CustomTokenRefreshView(TokenRefreshView):
    def post(self, request, *args, **kwargs):
        response = super().post(request, *args, **kwargs)
        if response.status_code == 200:
            # Add role to the response if needed
            refresh = RefreshToken(request.data.get('refresh'))
            user_id = refresh.payload.get('user_id')
            user = User.objects.get(id=user_id)
            response.data['role'] = user.role
        return response

class VerifyTokenView(APIView):
    permission_classes = [permissions.IsAuthenticated]

    def get(self, request):
        return Response({
            'message': 'Token is valid',
            'role': request.user.role,
            'email': request.user.email
        })

class RoleRequiredView(APIView):
    permission_classes = [permissions.IsAuthenticated]
    
    def get(self, request):
        # This will be overridden in child classes
        pass

class AdminOnlyView(RoleRequiredView):
    required_role = 'ADMIN'
    
    def get(self, request):
        if request.user.role != self.required_role:
            return Response({"error": "Admin access required"}, status=403)
        return Response({"message": "Welcome Admin!"})

class VendorOnlyView(RoleRequiredView):
    required_role = 'VENDOR'
    
    def get(self, request):
        if request.user.role != self.required_role:
            return Response({"error": "Vendor access required"}, status=403)
        return Response({"message": "Welcome Vendor!"})