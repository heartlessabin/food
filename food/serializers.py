from rest_framework import serializers
from .models import foods

class foodsSerializer(serializers.ModelSerializer):
    class Meta:
        model=foods
        fields='__all__'