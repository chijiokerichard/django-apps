from django.shortcuts import render
from django.http import HttpResponse
from  . models import Article

# Create your views here.
def Home(request):
    return HttpResponse("hellow")

def year_archived(request,year):
    a_list = Article.objects.get(pub_date__year=year)
    context={"year":year,"article_list":a_list}
    return render(request,"news/archive_year.html",context)

def month_archive(request,year,month):
    a_list = Article.objects.get(pub_date__year=year,pub_date__month=month)
    context={"year":month,"article_list":a_list}
    return render(request,"news/archive_year.html",context)

def article_detail(request,year,month,pk):
    a_list = Article.objects.get(pub_date__year=year,pub_date__month=month,id=pk)
    context={"article_list":a_list}
    return render(request,"news/archive_year.html",context)


