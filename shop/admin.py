from django.contrib import admin
from .models import CustomUser,Product,Category,Customer,Cart


# Register your models here.
admin.site.register(CustomUser)
admin.site.register(Product)
admin.site.register(Customer)
admin.site.register(Category)
admin.site.register(Cart)
