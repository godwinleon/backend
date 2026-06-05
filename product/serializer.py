
from rest_framework import serializers
from .models import product

class productserializer(serializers.ModelSerializer):
    image = serializers.SerializerMethodField()
    class Meta:
        model=product
        fields='__all__'
        
    def get_image(self, obj):
        request = self.context.get('request')
        if obj.image:
            return request.build_absolute_uri(obj.image.url)
        return None