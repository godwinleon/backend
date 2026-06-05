from .models import product
from .serializer import productserializer
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status

@api_view(['POST'])
def create_product(request):
    serializer = productserializer(data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({'message': 'category created', 'data': serializer.data}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

@api_view(['GET'])
def get_product(request):
    category=request.query_param.get('category')
    sort=request.query_param.get('sort')
    find=request.query_param.get('find')
    
        
    a = product.objects.all()
    if category: #filtering
        s=s.filter(category=category)
    if sort=='low':
        s=s.order_by('price')
    if sort=='high':
        s=s.order_by('-price')
    if find:
        s=s.filter(product_name_icontains=find)
    limit=request.query.param.get('limit')  #pagination
    offset=request.query.param.get('offset')
    if limit not in [None,''] and offset not in [None,'']:
        limit=int(limit)
        offset=int(offset)
        start=(offset*limit)
        end=(start+limit)
        s=s[start:end]
        serializer=productserializer(s,many=True,context={'request': request})
        return Response({'total':s.count(), 'data': serializer.data}, status=status.HTTP_200_OK)
    serializer = productserializer(a, many=True,context={'request': request})
    return Response({'message': 'product fetched', 'data': serializer.data}, status=status.HTTP_200_OK)
    

@api_view(['GET'])
def get_productid(request, pk):
    a = product.objects.get(pk=pk)
    serializer = productserializer(a)
    return Response({'message': 'product fetched', 'data': serializer.data}, status=status.HTTP_200_OK)


@api_view(['PUT'])
def update_product(request, pk):
    a = product.objects.get(pk=pk)
    serializer = productserializer(a, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({'message': 'product updated', 'data': serializer.data}, status=status.HTTP_200_OK)
    
    
@api_view(['DELETE'])
def delete_product(request, pk):
    a = product.objects.get(pk=pk)
    a.delete()
    return Response({'message': 'deleted'}, status=status.HTTP_204_NO_CONTENT)