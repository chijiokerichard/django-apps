from django.shortcuts import render
from django.shortcuts import render,get_object_or_404
from rest_framework.decorators import api_view
from .models import Products
from shop_app.serializers import ProductSerializer,LoginSerializers,SignUpSerializers
from rest_framework.response import Response
from rest_framework.authtoken.models import Token
from django.http import HttpResponse
from django.contrib.auth import authenticate
from rest_framework import status
from core.models import CustomUser


# Create your views here.

@api_view(["GET"])
def productsView(request):
    if request.method == "GET":
        product = Products.objects.all()
        serializer = ProductSerializer(product,many=True)
        return Response(serializer.data)





@api_view(["POST"])
def loginView(request):
    email = request.data.get("email")
    password = request.data.get("password")

    # authenticate() expects the exact username field (email in your case)
    user = authenticate(request, email=email, password=password)
    if user is not None:
        token, created = Token.objects.get_or_create(user=user)
        serializer = LoginSerializers(user)
        return Response(
            {"token": token.key, "user": serializer.data},
            status=status.HTTP_200_OK
        )

    return Response(
        {"error": "Invalid credentials"},
        status=status.HTTP_400_BAD_REQUEST
    )

def signUpView(request):
    if request.method == "POST":
        username=request.data.get("username")
        email=request.data.get("email")
        print(email)
        user = get_object_or_404(CustomUser,username=username,email=email)
        if user is not None:
            return Response({"message":"user already existed"},status=status.HTTP_409_CONFLICT)