from django.db import models
from datetime import datetime


class Category(models.Model):
    name = models.CharField(max_length=150)
    
    def __str__(self):
        return self.name
    
    def __repr__(self):
        return f"Pk: {self.pk}. Name: {self.name}"
    

class News(models.Model):
    name = models.CharField(max_length=255)
    content = models.TextField()
    image = models.ImageField(upload_to='images/', blank=True, null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    category = models.ForeignKey(Category, on_delete=models.CASCADE)
    
    def __str__(self):
        return self.name
    
    def __repr__(self):
        return f"Pk: {self.pk}. Name: {self.name}"