from django.urls import path
from .views import productsView,loginView,signUpView


urlpatterns = [
    path("products",productsView,name="products"),
    path("login",loginView,name="login"),
    path("signup",signUpView,name="signup"),
]
