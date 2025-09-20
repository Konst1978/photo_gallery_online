from django.contrib import admin
from .models import Category, Photo, Comment, Like

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    prepopulated_fields = {"slug": ("name",)}
    list_display = ("id", "name", "slug")
    search_fields = ("name",)

@admin.register(Photo)
class PhotoAdmin(admin.ModelAdmin):
    list_display = ("id", "title", "owner", "status", "likes_count", "created_at")
    list_filter = ("status", "created_at", "categories")
    search_fields = ("title", "owner__username")
    autocomplete_fields = ("categories",)
    actions = ("approve_selected", "reject_selected")

    @admin.action(description="Одобрить выбранные фото")
    def approve_selected(self, request, queryset):
        updated = queryset.update(status="APPROVED")
        self.message_user(request, f"Одобрено: {updated}")

    @admin.action(description="Отклонить выбранные фото")
    def reject_selected(self, request, queryset):
        updated = queryset.update(status="REJECTED")
        self.message_user(request, f"Отклонено: {updated}")

admin.site.register(Comment)
admin.site.register(Like)
