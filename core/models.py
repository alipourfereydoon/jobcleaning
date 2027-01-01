from django.db import models
class ContactMessage(models.Model):
    name=models.CharField(max_length=120)
    email=models.EmailField()
    service_type=models.CharField(max_length=120,blank=True)
    message=models.TextField(blank=True)
    created_at=models.DateTimeField(auto_now_add=True)
    def __str__(self): return f"{self.name} <{self.email}>"
