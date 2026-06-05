from rest_framework import serializers
from.models import Cart
from product.serializer import productserializer

class Cartserializer(serializers.ModelSerializer):
    product=productserializer(read_only=True)
    class Meta:
        model=Cart
        fields='__all__'
        
        
class Cartdetail(serializers.ModelSerializer):
    class Meta:
        model=Cart
        fields='__all__'