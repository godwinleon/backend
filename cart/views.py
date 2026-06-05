from .models import Cart
from .serializer import Cartserializer,Cartdetail
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status


@api_view(['POST'])
def create_cart(request):
    user=request.data.get('user')
    product=request.data.get('product')
    quantity=request.data.get('quantity')
    
    cart=Cart.objects.filter(user=user,product=product)
    
    if cart.exists():
        return Response({'message':'already exist'},status=status.HTTP_400_BAD_REQUEST)
    Cart.object.create(user_id=user,product_id=product,quantity=quantity)
    return Response({'message':'cart added successfully'},status=status.HTTP_200_OK)
    
    
@api_view(['GET'])
def get_cart(request):
    cart=request.data.get('cart')
    a = Cart.objects.all()
    if cart:
        s=s.filter(user=cart)
    serializer = Cartserializer(a, many=True,context={'request': request})
    return Response({'message': 'cart fetched', 'data': serializer.data}, status=status.HTTP_200_OK)

@api_view(['DELETE'])
def delete_cart(request,pk):
    s =Cart.objects.get(pk=pk)
    s.delete()
    return Response({'message': 'deleted'}, status=status.HTTP_204_NO_CONTENT)

@api_view(['PUT'])
def update_cart(request,pk):
    action=request.data.get('action')
    value=Cart.objects.get(pk=pk)
    
    if action=='increase':
        value.quantity+=1
        
    if action=='decrease':
        value.quantity-=1
        
        
    value.save()
    serializer=Cartserializer(value)
    return Response({'message':'value updated successfully'},status=status.HTTP_200_OK)
        
    
