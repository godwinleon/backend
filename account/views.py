from .models import user
from .serializer import userserializer
from rest_framework.decorators import api_view
from rest_framework.response import Response
from rest_framework import status


@api_view(['POST'])
def register_user(request):
    a = request.data.get('phoneno')
    b = request.data.get('email')
    c = request.data.get('password')
    d = request.data.get('confirm')
    e = len(a)
    serializer = userserializer(data=request.data)
    if e != 10:
        return Response({"error": "invalid phoneno"}, status=status.HTTP_400_BAD_REQUEST)
    if user.objects.filter(email=b).exists():
        return Response({"error": "email already exist"}, status=status.HTTP_400_BAD_REQUEST)
    if c != d:
        return Response({"error": "password does not exist"}, status=status.HTTP_400_BAD_REQUEST)
    if serializer.is_valid():
        serializer.save()
        return Response({'message': 'user created', 'data': serializer.data}, status=status.HTTP_201_CREATED)
    return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
def login_user(request):
    b = request.data.get('email')
    c = request.data.get('password')
    if user.objects.filter(email=b).exists():
        d = user.objects.filter(email=b).first()
        serializer = userserializer(d)
        if d.password == c:
            serializer = userserializer(d)
            return Response({'message': 'login successful', 'data': serializer.data}, status=status.HTTP_200_OK)
        else:
            return Response({'message': 'invalid password'}, status=status.HTTP_400_BAD_REQUEST)
    else:
        return Response({'message': 'email does not exist'}, status=status.HTTP_400_BAD_REQUEST)


@api_view(['GET'])
def get_user(request):
    name = request.query_params.get('name')
    password = request.query_params.get('password')
    email = request.query_params.get('email')
    phoneno = request.query_params.get('phoneno')
    a = user.objects.all()
    if name:
        a = a.filter(journal__icontains=name)
    if password:
        a = a.filter(author__icontains=password)
    if email:
        a = a.filter(journal__icontains=email)
    if phoneno:
        a = a.filter(journal__icontains=phoneno)

    serializer = userserializer(a, many=True)
    return Response({'message': 'email fetched', 'data': serializer.data}, status=status.HTTP_200_OK)


@api_view(['GET'])
def get_userid(request, pk):
    a = user.objects.get(pk=pk)
    serializer = userserializer(a)
    return Response({'message': 'email fetched', 'data': serializer.data}, status=status.HTTP_200_OK)


@api_view(['PUT'])
def update_user(request, pk):
    a = user.objects.get(pk=pk)
    serializer = userserializer(a, data=request.data)
    if serializer.is_valid():
        serializer.save()
        return Response({'message': 'email updated', 'data': serializer.data}, status=status.HTTP_200_OK)


@api_view(['DELETE'])
def delete_user(request, pk):
    a = user.objects.get(pk=pk)
    a.delete()
    return Response({'message': 'deleted'}, status=status.HTTP_204_NO_CONTENT)
