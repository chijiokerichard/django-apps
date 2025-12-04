from rest_framework import serializers

from .models import Products
from core.models import CustomUser

class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Products
        fields=[
            "id","name","slug","image","description","category","price"
            ]

class LoginSerializers(serializers.ModelSerializer):
    class Meta:
        model=CustomUser
        fields=[
            "id","username","email","is_staff"
            ]
class SignUpSerializers(serializers.ModelSerializer):
    class Meta:
        model=CustomUser
        fields=[
            "id","username","email",
            ]