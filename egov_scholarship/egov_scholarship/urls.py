from django.contrib import admin
from django.urls import path
from django.conf import settings
from django.conf.urls.static import static

from scholarship.views import ScholarshipListCreateView, ScholarshipDetailView
from inquire.views import InquireCreateView

urlpatterns = [
    path('admin/', admin.site.urls),

    # Scholarship Endpoints
    path('scholarships/', ScholarshipListCreateView.as_view(), name='scholarship-list'),
    path('scholarships/<slug:slug>/', ScholarshipDetailView.as_view(), name='scholarship-detail'),

    # Inquire Endpoint
    path('inquire/', InquireCreateView.as_view(), name='inquire-create'),
]

# ✅ Media file serving in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
