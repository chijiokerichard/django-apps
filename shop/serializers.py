from rest_framework import serializers
from .models import Product,Category

class ProductSerializers(serializers.ModelSerializer):
    class Meta:
        model=Product
        fields=[
            "product_id","product_name","product_price","pub_date","stock","category"
        ]


class CategorySerializers(serializers.ModelSerializer):
    class Meta:
        model=Category
        fields="all"

class LoginSerializers(serializers.ModelSerializer):
    class Meta:
        fields=[
            "email","password"
        ]