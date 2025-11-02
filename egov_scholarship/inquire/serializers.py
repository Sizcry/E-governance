from rest_framework import serializers
from .models import Inquire

class InquireSerializer(serializers.ModelSerializer):
    class Meta:
        model = Inquire
        fields = '__all__'
        read_only_fields = ['submitted_at']
