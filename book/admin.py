from django.contrib import admin
from .models import Author, AuthorProfile, Category, Book

admin.site.register(Author)
admin.site.register(AuthorProfile)
admin.site.register(Category)
admin.site.register(Book)