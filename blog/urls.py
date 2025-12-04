from django.urls import path
from blog.views import HomeView,DetailPage


urlpatterns=[
    path("",HomeView.as_view(),name="home"),
    path("detatil/<slug:slug>/",DetailPage,name="detail"),
]