from rest_framework import generics
from django.utils.timezone import now
from .models import Scholarship
from .serializers import ScholarshipSerializer
from .pagination import ScholarshipPagination


class ScholarshipListCreateView(generics.ListCreateAPIView):
    serializer_class = ScholarshipSerializer
    pagination_class = ScholarshipPagination

    def get_queryset(self):
        today = now().date()
        active = Scholarship.objects.filter(deadline__gte=today).order_by('deadline')
        expired = Scholarship.objects.filter(deadline__lt=today).order_by('-deadline')
        return list(active) + list(expired)


class ScholarshipDetailView(generics.RetrieveAPIView):
    queryset = Scholarship.objects.all()
    serializer_class = ScholarshipSerializer
    lookup_field = 'slug'