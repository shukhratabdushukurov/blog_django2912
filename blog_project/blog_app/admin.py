from django.contrib import admin

# Register your models here.
# Регистрация таблиц для админ-панели

from .models import Category, FAQ, ContactMessage
from .models import Article, ArticleImage, ArticleComment


class ArticleImageInLine(admin.TabularInline):
    model = ArticleImage

class ArticleCommentInLine(admin.TabularInline):
    model = ArticleComment

class ArticleAdmin(admin.ModelAdmin):
    list_display = ['id', 'name', 'views_quantity', 'category', 'author', 'created_at', 'updated_at']
    list_display_links = ['id', 'name']
    list_editable = ['category', 'author']
    list_filter = ['category', 'author']
    inlines = [ArticleImageInLine, ArticleCommentInLine]


admin.site.register(Category)
admin.site.register(FAQ)
admin.site.register(ArticleComment)
admin.site.register(Article, ArticleAdmin)
admin.site.register(ContactMessage)
