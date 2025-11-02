from rest_framework import generics
from .models import Inquire
from .serializers import InquireSerializer

class InquireCreateView(generics.CreateAPIView):
    queryset = Inquire.objects.all()
    serializer_class = InquireSerializer
