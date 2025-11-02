from django.urls import path
from .views import ScholarshipListCreateView, ScholarshipDetailView

urlpatterns = [
    path('', ScholarshipListCreateView.as_view(), name='scholarship-list'),
    path('<slug:slug>/', ScholarshipDetailView.as_view(), name='scholarship-detail'),
]
