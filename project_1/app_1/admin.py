from django.contrib import admin
from .models import User, Profile, Comment, Rating, Product, Cart, PaymentSystem, ProductHistory


admin.site.register(User)
admin.site.register(Profile)
admin.site.register(Comment)
admin.site.register(Rating)
admin.site.register(Product)
admin.site.register(Cart)
admin.site.register(PaymentSystem)
admin.site.register(ProductHistory)
