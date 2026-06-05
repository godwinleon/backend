from django.db import models

class category(models.Model):
    cat_id=models.IntegerField()
    cat_name=models.CharField(max_length=100)
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    
    
    def __str__(self):
        return self.cat_name
