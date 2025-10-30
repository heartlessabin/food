from rest_framework import serializers
from .models import addcart

class addcartSerializer(serializers.ModelSerializer):
    class Meta:
        model=addcart
        fields='__all__'