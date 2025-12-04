from django.db import models
from django.utils.text import slugify

# Create your models here.

class Products(models.Model):
    CATEGORY=(
        ("Electronics","ELECTRONICS"),
        ("Groceries","GROCERIES"),
        ("Clothings","CLOTHINGS"),
        )
    name=models.CharField(max_length=100)
    slug=models.SlugField(blank=True,null=True)
    image=models.ImageField(upload_to="product_img")
    description=models.TextField(blank=True,null=True)
    price=models.DecimalField(max_digits=10,decimal_places=2,default=0)
    category=models.CharField(max_length=15,blank=True,null=True,choices=CATEGORY)

    def __str__(self):
        return self.name
    
    def save(self,*args,**kwargs):
        if not self.slug:
            self.slug =slugify(self.name)
            unique_slug=self.slug
            counter =1
            if  Products.objects.filter(slug=unique_slug).exists():
                unique_slug=f"{self.slug}-{counter}"
                counter+=1
            self.slug=unique_slug
        super().save(*args,**kwargs)
