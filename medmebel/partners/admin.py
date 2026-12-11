from django.contrib import admin
from .models import PartnerType, Partner, ProductType, Product, MaterialType, Sale, Manager, RatingHistory


@admin.register(PartnerType)
class PartnerTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'coefficient')


@admin.register(Partner)
class PartnerAdmin(admin.ModelAdmin):
    list_display = ('name', 'partner_type', 'rating', 'phone')
    list_filter = ('partner_type',)
    search_fields = ('name', 'inn')


@admin.register(ProductType)
class ProductTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'coefficient')


@admin.register(Product)
class ProductAdmin(admin.ModelAdmin):
    list_display = ('article', 'name', 'product_type', 'min_partner_price')


@admin.register(MaterialType)
class MaterialTypeAdmin(admin.ModelAdmin):
    list_display = ('name', 'defect_percent')


@admin.register(Sale)
class SaleAdmin(admin.ModelAdmin):
    list_display = ('partner', 'product', 'quantity', 'sale_date')


@admin.register(Manager)
class ManagerAdmin(admin.ModelAdmin):
    list_display = ('full_name',)


@admin.register(RatingHistory)
class RatingHistoryAdmin(admin.ModelAdmin):
    list_display = ('partner', 'manager', 'old_rating', 'new_rating', 'change_date')