from django.urls import path
from .views import get_cart,create_cart,update_cart,delete_cart

urlpatterns=[
    path('getcart/',get_cart,name='get_user'),
    path ('createcart',create_cart,name='create_cart'),
    path('updatecart/<int:pk>/',update_cart,name='update_cart'),
    path('deletecart/<int:pk>/',delete_cart,name='delete_cart')
    
    
]