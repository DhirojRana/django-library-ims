from django.contrib import admin
from .models import IssuedBook

class IssuedBookAdmin(admin.ModelAdmin):
    list_display = ('id', 'book', 'member', 'issue_date', 'return_date', 'status')
    list_filter = ('status',)
    search_fields = ('book__title', 'member__member_id')
    ordering = ('-issue_date',)

admin.site.register(IssuedBook, IssuedBookAdmin)