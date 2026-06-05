from .models import category
from .serializer import categoryserializer
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status


@api_view(['POST'])
def create_category(request):
    serializer = categoryserializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({'message': 'category created', 'data': serializer.data}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def get_category(request):
    a = category.objects.all()
    serializer = categoryserializer(a, many=True)
    return Response({'message': 'category fetched', 'data': serializer.data}, status=status.HTTP_200_OK)

@api_view(['GET'])
def get_categoryid(request, pk):
    a = category.objects.get(pk=pk)
    serializer = categoryserializer(a)
    return Response({'message': 'email fetched', 'data': serializer.data}, status=status.HTTP_200_OK)


@api_view(['PUT'])
def update_category(request, pk):
    a = category.objects.get(pk=pk)
    serializer = categoryserializer(a, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({'message': 'category updated', 'data': serializer.data}, status=status.HTTP_200_OK)
    
    
@api_view(['DELETE'])
def delete_category(request, pk):
    a = category.objects.get(pk=pk)
    a.delete()
    return Response({'message': 'deleted'}, status=status.HTTP_204_NO_CONTENT)