from django.urls import path
from .views import register_user,login_user,get_user,get_userid,update_user,delete_user

urlpatterns=[
    path ('login',login_user,name='login_user'),
    path ('create',register_user,name='create_user'),
    path('get',get_user,name='get_user'),
    path('getid/<int:pk>/',get_userid,name='get_userid'),
    path('update/<int:pk>/',update_user,name='update_user'),
    path('delete/<int:pk>/',delete_user,name='delete_user')
    
]