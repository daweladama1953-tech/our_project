from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response 

from rest_framework import generics, permissions
from .serializers import RegisterSerializer, UserSerializer

@api_view(['GET'])
@permission_classes([AllowAny])
def hello(request):
    return Response({"message": "hello World"})

class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [permissions.AllowAny]

class MeView(generics.RetrieveAPIView):
    serializer_class = UserSerializer

    def get_object(self):
        return self.request.user  