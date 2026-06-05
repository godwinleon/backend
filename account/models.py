from django.db import models

class user(models.Model):
    name=models.CharField(max_length=50)
    email=models.EmailField(max_length=70)
    password=models.CharField(max_length=30)
    
    phoneno=models.CharField(max_length=100)
    
    
    def __str__(self):
        return self.name
