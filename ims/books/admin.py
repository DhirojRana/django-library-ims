from django.contrib import admin
from .models import Book

class BookAdmin(admin.ModelAdmin):
    list_display = ('id', 'book_id', 'title', 'author', 'category', 'quantity', 'created_at')
    list_filter = ('category', 'author')
    search_fields = ('title', 'book_id', 'isbn')
    ordering = ('title',)

admin.site.register(Book, BookAdmin)