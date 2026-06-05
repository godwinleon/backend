from django.urls import path
from .views import create_category,get_category,get_categoryid,update_category,delete_category

urlpatterns=[
    
    path ('createcat',create_category,name='create_category'),
    path('getcat',get_category,name='get_category'),
    path('getcatid/<int:pk>/',get_categoryid,name='get_categoryid'),
    path('updatecat/<int:pk>/',update_category,name='update_category'),
    path('deletecat/<int:pk>/',delete_category,name='delete_category')
    
]