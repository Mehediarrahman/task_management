from django.db import models
from django.contrib.auth.models import AbstractUser


class CustomUserModel(AbstractUser):
    profile_picture = models.ImageField(upload_to="Media/user_profiles", null=True)
    bio = models.TextField(null=True)


class TaskModel(models.Model):
    PRIORITY=[
        ("Low","Low"),
        ("Medium","Medium"),
        ("High","High"),
       
      
    ]
    STATUS=[
        ("Pending","Pending"),
        ("In-progress","In-progress"),
        ("Completed","Completed"),
       
      
    ]
    title = models.CharField( max_length=150, null=True)
    description =  models.TextField(null=True)
    due_date = models.DateField(auto_now_add=True,null=True)
    priority = models.CharField(choices=PRIORITY,null=True)
    status = models.CharField(choices=STATUS,null=True)


    def __str__(self):
        return self.title



# Create your models here.
