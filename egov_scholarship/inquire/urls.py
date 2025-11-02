from django.urls import path
from .views import InquireCreateView

urlpatterns = [
    path('', InquireCreateView.as_view(), name='inquire-create'),
]
