from django.shortcuts import render
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status
from .models import foods
from .serializers import foodsSerializer

# Create your views here.
@api_view(['GET'])
def get_users(request):
    food=foods.objects.all()
    serializer=foodsSerializer(food,many=True)
    return Response(serializer.data)


@api_view(['POST'])
def create_users(request):
    serializer=foodsSerializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response(serializer.data,status=status.HTTP_201_CREATED)
    return Response(serializer.errors,status=status.HTTP_400_BAD_REQUEST)

@api_view(['PUT'])
def update_users(request,pk):
    product=foods.objects.get(pk=pk)
    serializer=foodsSerializer(product,data=request.data)
    if serializer.is_valid():
      serializer.save()
      return Response({'message': 'foods updated','foods': serializer.data},status=status.HTTP_201_CREATED)
    return Response(serializer.error_messages,status=status.HTTP_400_BAD_REQUEST)

@api_view(['DELETE'])
def delete_users(request,pk):
   product=foods.objects.get(pk=pk)
   product.delete()
   return Response(status=status.HTTP_204_NO_CONTENT)

@api_view(['GET'])
def get_products(request):
    foodname=request.query_params.get('foodname',None)
    category=request.query_params.get('category',None)
    if foodname:
        products=foods.objects.filter(foodname__icontains=foodname)
    elif category:
        products=foods.objects.filter(category__icontains=category)
    else:
        products=foods.objects.all()
    serializer=foodsSerializer(products,many=True)
    return Response(serializer.data)   