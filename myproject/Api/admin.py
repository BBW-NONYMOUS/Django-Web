from django.contrib import admin
from .models import Reservation, Post, Page_list

# Register your models here.

admin.site.register(Reservation)
admin.site.register(Post)
admin.site.register(Page_list)
