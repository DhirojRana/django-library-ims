from django.contrib import admin
from .models import Author
# Register your models here.

class AuthorAdmin(admin.ModelAdmin):
    list_display = ('id','name','created_at')
    search_fields = ('name',)
    ordering = ('name',)
    
admin.site.register(Author, AuthorAdmin)