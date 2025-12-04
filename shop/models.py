from django.db import models
import uuid
from django.contrib.auth.models import AbstractUser, BaseUserManager


# ✅ Custom User Manager
class CustomUserManager(BaseUserManager):
    def create_user(self, email, username, password=None, **extra_fields):
        if not email:
            raise ValueError("The Email field is required")
        email = self.normalize_email(email)
        user = self.model(email=email, username=username, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_superuser(self, email, username, password=None, **extra_fields):
        extra_fields.setdefault("is_staff", True)
        extra_fields.setdefault("is_superuser", True)
        extra_fields.setdefault("is_active", True)

        if extra_fields.get("is_staff") is not True:
            raise ValueError("Superuser must have is_staff=True.")
        if extra_fields.get("is_superuser") is not True:
            raise ValueError("Superuser must have is_superuser=True.")

        return self.create_user(email, username, password, **extra_fields)


# ✅ Custom User Model
class CustomUser(AbstractUser):
    username = models.CharField(max_length=120, unique=True)
    email = models.EmailField(unique=True)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = ["username"]  # ✅ must include username since email is used for login
    objects = CustomUserManager()

    def __str__(self):
        return self.email


class Category(models.Model):
    name=models.CharField(max_length=150)
    def __str__(self):
        return self.name


class Product(models.Model):
    product_id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    product_name = models.CharField(max_length=150)
    product_price = models.IntegerField(default=0)
    pub_date = models.DateTimeField(auto_now_add=True)
    stock = models.IntegerField(default=0)
    category = models.ForeignKey(Category,on_delete = models.CASCADE,related_name="pro_category")

    def __str__(self):
        return f"{self.product_name} ({self.product_id})"

class Customer(models.Model):
    customer_id = models.UUIDField(default=uuid.uuid4, editable=False, unique=True)
    customer_name = models.CharField(max_length=150)
    customer_email = models.EmailField(unique=True)
    customer_phone = models.CharField(max_length=15)
    address = models.TextField()

    def __str__(self):
        return f"{self.customer_name} ({self.customer_id})"


class Cart(models.Model):
    product_name=models.ForeignKey(Product,on_delete=models.CASCADE)
    qty=models.IntegerField(default=1)
    created_at=models.DateTimeField(auto_now_add=True)

    # def total(self):
    #     return self.product_name.product_price * self.qty
    
    def __str__(self):
        return f"total amounts = {product_price} "
