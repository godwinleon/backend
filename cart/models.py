from django.db import models
from account.models import user
from product.models import product

class Cart(models.Model):
    user=models.ForeignKey(user,on_delete=models.CASCADE,related_name='cart')
    product=models.ForeignKey(product,on_delete=models.CASCADE,related_name='cart')
    quantity=models.IntegerField()
    
    def __str__(self):
        return 'Cart'
    
    
