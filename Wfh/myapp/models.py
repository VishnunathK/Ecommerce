from django.db import models

# Create your models here.
class Myprojectdb(models.Model):
    username = models.CharField(max_length=50, null=True)
    email = models.CharField(max_length=50, null=True)
    password = models.CharField(max_length=50, null=True)
    confirmpassword = models.CharField(max_length=50, null=True)

class Categories(models.Model):
    c_name=models.CharField(max_length=50,null=True)
    c_image=models.ImageField(upload_to="category",null=True,blank=True)

class Product(models.Model):
    category = models.ForeignKey(Categories, on_delete=models.CASCADE, null=True)
    product_name=models.CharField(max_length=100,null=True)
    brand_name=models.CharField(max_length=100,null=True)
    description=models.CharField(max_length=100,null=True)
    price=models.IntegerField(null=True,blank=True)
    p_image=models.ImageField(upload_to="product",null=True,blank=True)

class Cartdata(models.Model):
    username=models.CharField(max_length=100,null=True,blank=True)
    product_name=models.CharField(max_length=100,null=True)
    brand_name=models.CharField(max_length=50,null=True)
    description=models.CharField(max_length=500,null=True)
    price=models.IntegerField(null=True,blank=True)
    quantity=models.IntegerField(null=True,blank=True)
    totalprice=models.IntegerField(null=True,blank=True)

class ContactMessage(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    timestamp = models.DateTimeField(auto_now_add=True)

class Order(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField()
    mobile = models.CharField(max_length=15)
    address = models.TextField()
    city = models.CharField(max_length=50)
    state = models.CharField(max_length=50)
    total_amount = models.DecimalField(max_digits=10, decimal_places=2)
    created_at = models.DateTimeField(auto_now_add=True)