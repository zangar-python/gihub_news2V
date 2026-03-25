from django.db import models

# Create your models here.



class Article(models.Model):
    title = models.CharField(max_length=300)
    link = models.CharField(max_length=500)
    parse_at = models.DateTimeField(auto_now_add=True)
    img_url = models.CharField(max_length=1500)
    def __str__(self):
        return self.title
    
    class Meta:
        ordering = ['-parse_at']
        

class Content(models.Model):
    title = models.CharField(max_length=300)
    text = models.TextField()
    def __str__(self):
        return self.title
    
class ContentPrice(models.Model):
    title = models.CharField(max_length=150,default="Subscribe classsic")
    description = models.TextField(default="Subscribe to classic trafic")
    price = models.DecimalField(max_digits=8,decimal_places=2,default=1.0)
    
    def __str__(self):
        return f"{self.title} : {self.price}"