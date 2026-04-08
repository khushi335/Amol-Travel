from django.contrib import admin
from .models import Package, Destination , TravelRequest,Blog

# Register your models here.
admin.site.register(Package)
admin.site.register(Destination)
    
@admin.register(TravelRequest)
class TravelRequestAdmin(admin.ModelAdmin):
    list_display = ("destination", "depart_date", "return_date", "duration", "created_at")
    list_filter = ("destination", "depart_date", "return_date", "created_at")
    search_fields = ("destination", "duration")
    ordering = ("-created_at",)
    
@admin.register(Blog)
class BlogAdmin(admin.ModelAdmin):
    list_display = ('title', 'author', 'category', 'created_at')
    list_filter = ('category', 'created_at')
    search_fields = ('title', 'author', 'category')