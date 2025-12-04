from django.db import models

# Create your models here.

class Blog(models.Model):
    title= models.CharField(max_length=200)
    content = models.TextField(blank=True)
    author = models.ForeignKey("Author", on_delete=models.CASCADE)
    slug= models.SlugField(default="first_post",blank=False)
    pub_date = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.title} by {self.author}"
    

class Author(models.Model):
    name= models.CharField(max_length=100)
    age = models.IntegerField(default=0)
    pub_date = models.DateTimeField(auto_now_add=True)
    def __str__(self):
        return f"{self.name} age {self.age}"


