from django.contrib import admin
from .models import Product, ProductVariant, ProductImage


class ProductVariantInline(admin.TabularInline):
    model = ProductVariant
    extra = 0


class ProductImageInline(admin.TabularInline):
    model = ProductImage
    extra = 0


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ("name", "drop", "is_active")
    list_filter = ("drop", "is_active")
    search_fields = ("name",)

    inlines = [
        ProductVariantInline,
        ProductImageInline,
    ]
