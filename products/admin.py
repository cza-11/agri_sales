from django.contrib import admin
from .models import Product, Category


class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name', 'description', 'parent', 'created_at')
    search_fields = ('name',)
    list_filter = ('parent',)


class ProductAdmin(admin.ModelAdmin):
    list_display = ('name', 'price', 'stock', 'category', 'is_active', 'created_at')
    search_fields = ('name', 'description')
    list_filter = ('category', 'is_active')
    date_hierarchy = 'created_at'


admin.site.register(Category, CategoryAdmin)
admin.site.register(Product, ProductAdmin)
