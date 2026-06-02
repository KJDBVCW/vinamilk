from django.db import models

class Staff(models.Model):
    
    fullName = models.CharField(max_length=255)
    email = models.EmailField()
    phone = models.CharField(max_length=20)
    department = models.CharField(max_length=50)
    position = models.CharField(max_length=100)
    salary = models.IntegerField(default=0)
    address = models.TextField(blank=True)
    status = models.CharField(max_length=20, default="active")
    joinDate = models.DateField(auto_now_add=True)

    def __str__(self):
        return self.fullName