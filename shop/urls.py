from django.contrib import admin
from django.urls import path
from .views import ProductView,CategoryView,add_to_cart,login_view

urlpatterns = [
    path('products/', ProductView.as_view(), name='product-list'),
    path('Categories/', CategoryView.as_view(), name='product_category-list'),
    path('add_item/<int:id>', add_to_cart, name='cart'),
    path('create/login', login_view, name='login'),
]
