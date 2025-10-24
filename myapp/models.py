from django.db import models

# Create your models here.
class Employee(models.Model):
    firstname=models.CharField(max_length=255)
    lastname=models.CharField(max_length=255)
    salary=models.IntegerField()
class User(models.Model):
    username=models.CharField(max_length=100)
    email=models.EmailField(unique=True)
    password=models.CharField(max_length=100)

class Blogpost(models.Model):
    title=models.CharField(max_length=50)
    post=models.CharField(max_length=500,default="")
    thumbnail=models.ImageField(upload_to="images/",null=True,blank=True)
    def __str__(self):
        return self.title