from django.contrib import admin
from .models import Book, Author, Publisher, Address, Student

admin.site.register(Book)
admin.site.register(Author)
admin.site.register(Publisher)
admin.site.register(Address)
admin.site.register(Student)