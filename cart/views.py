from django.shortcuts import render
from rest_framework.response import Response
from rest_framework.decorators import api_view
from rest_framework import status
from .serializers import addcartSerializer
from .models import addcart
import random
# Create your views here.

@api_view(['GET'])
def get_users(request):
    addcarts=addcart.objects.all()
    serializer=addcartSerializer(addcarts,many=True)
    return Response(serializer.data)

@api_view(['POST'])
def create_users(request):
    serializer=addcartSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def get_byid(request,pk):
   product=addcart.objects.get(pk=pk)
   serializer=addcartSerializer(product)
   return Response(serializer.data)