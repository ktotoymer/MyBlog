from django.contrib import admin

from .models import Post, Category, Tag, Comment


# Register your models here.
@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ['title', 'slug', 'content', 'is_published']
    list_editable = ['content', 'is_published']
    list_display_links = ['title']
    ordering = ['time_create']
    list_per_page = 5

@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ['name', 'slug']
    list_display_links = ['name']
    ordering = ['name']
    list_per_page = 5

@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ['name']

@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ['name', 'content', 'grade']
