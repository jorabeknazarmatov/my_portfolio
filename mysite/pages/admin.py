from django.contrib import admin
from .models import *

# Register your models here.
class AdminPortfolio(admin.ModelAdmin):
    list_display = ('id', 'project_name', 'category','demo_link'.split('https://')[0], 'create_at', 'update_at')
    list_filter = ('category', 'update_at',)
    filter_horizontal = ('stacks',)
    search_fields = ('project_name', 'description', 'demo_link')
    list_display_links = ('id', 'project_name', 'category',)

class AdminStack(admin.ModelAdmin):
    list_display = ("id", 'name',)

class AdminCategory(admin.ModelAdmin):
    list_display = ('id', 'title', 'is_active')
    list_editable = ['is_active']
    list_display_links = ('id', 'title',)

admin.site.register(Category, AdminCategory)
admin.site.register(Stack, AdminStack)
admin.site.register(Portfolio, AdminPortfolio)