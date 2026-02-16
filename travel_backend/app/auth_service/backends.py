# backends.py (create new file)
from django.contrib.auth.backends import ModelBackend
from .models import User

class EmailBackend(ModelBackend):
    def authenticate(self, request, password=None, email=None, **kwargs):
        try:
            # Note we use username parameter to match Django's expected signature
            user = User.objects.get(email=email)
            if user.check_password(password) and self.user_can_authenticate(user):
                return user
            return None
        except User.DoesNotExist:
            return None