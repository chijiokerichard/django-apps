from django.urls import path
from . import views


urlpatterns = [
    path("",views.Home,name="home"),
    path("article/<int:year>/",views.year_archived),
    path("articles/<int:year>/<int:month>/", views.month_archive),
    path("articles/<int:year>/<int:month>/<int:pk>/", views.article_detail),


]
