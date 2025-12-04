from django.contrib.auth import authenticate
import json
from .serializers import ProductSerializers,CategorySerializers
from .models import Product,Category,Cart
from rest_framework.views import APIView
from rest_framework.response import Response
from django.http.response import JsonResponse
from rest_framework import status
from django.views.decorators.csrf import csrf_exempt
from django.shortcuts import get_object_or_404



    # if request.method == "POST":
    #     username = data.get("username")
    #     password = data.get("password")
@csrf_exempt
def login_view(request):
    if request.method == "POST":
        print(request.get("username")) 


class ProductView(APIView):
    def get(self, request):
        products = Product.objects.all()
        serializer = ProductSerializers(products, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)


class CategoryView(APIView):
    def get(self, request):
        product_categories = Category.objects.all()
        serializer = ProductSerializers(product_categories, many=True)
        return Response(serializer.data, status=status.HTTP_200_OK)



def add_to_cart(requet,id):
    product = get_object_or_404(Product,id=id)
    cart_item,created = Cart.objects.get_or_create(product,product)
    if not created:
        cart_item.qty+=1
        cart_item.product_name.product_price*cart_item.qty
        cart_item.save()
    print(cart_item)