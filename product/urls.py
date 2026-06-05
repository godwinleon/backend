from django.urls import path
from .views import create_product,get_product,get_productid,update_product,delete_product

urlpatterns=[
    
    path ('createprod',create_product,name='create_product'),
    path('getprod',get_product,name='get_product'),
    path('getprodid/<int:pk>/',get_productid,name='get_product'),
    path('updateprod/<int:pk>/',update_product,name='update_product'),
    path('deleteprod/<int:pk>/',delete_product,name='delete_product')
    
]