# blog/admin.py
from django.contrib import admin
from .models import Post

@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    # Replace 'date_posted' with whatever field name is in your Post model
    list_display = ('title', 'author', 'date_posted')
    list_filter = ('date_posted',)
