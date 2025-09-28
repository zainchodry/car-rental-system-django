from django.contrib import admin
from .models import CarCategory, Car

@admin.register(CarCategory)
class CarCategoryAdmin(admin.ModelAdmin):
    list_display = ("id", "name")

@admin.register(Car)
class CarAdmin(admin.ModelAdmin):
    list_display = ("id", "brand", "name", "model_year", "price_per_day", "available")
    list_filter = ("available", "brand", "category")
