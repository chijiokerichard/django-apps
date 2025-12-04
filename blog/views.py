from django.shortcuts import render
from django.shortcuts import get_object_or_404
from blog.models import Blog,Author
from django.views import generic



# Create your views here.

# this method or down below

# class HomeView(generic.ListView):
#     model = Blog
#     context_object_name="post"
#     queryset=Blog.objects.filter(author__age__gte=20)[:2]
#     template_name="blog/home.html"
    
class HomeView(generic.ListView):
    model = Blog
    context_object_name="post"
    # queryset=Blog.objects.filter(author__age__gte=20)[:2]
    template_name="blog/home.html"
    # def get_queryset(self):
    #     return Blog.objects.filter(title__contains="young").all()
    
    def get_context_data(self, **kwargs):
        context = super(HomeView,self).get_context_data(**kwargs)
        context["monkey"] = "waterwater"
        return context
    


def DetailPage(request,slug):
    blog = get_object_or_404(Blog,slug=slug)
    return render(request,"blog/detail.html",{"blog":blog})