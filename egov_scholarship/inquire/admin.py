from django.contrib import admin
from .models import Inquire

@admin.register(Inquire)
class InquireAdmin(admin.ModelAdmin):
    list_display = ['name', 'email', 'scholarship', 'submitted_at']
    list_filter = ['scholarship']
