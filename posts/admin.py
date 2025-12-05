from django.contrib import admin
from .models import Category, Tag, Post, Comment


@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


@admin.register(Tag)
class TagAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)


class CommentInline(admin.TabularInline):
    model = Comment
    extra = 0
    fields = ('author', 'content', 'approved', 'created_date')
    readonly_fields = ('created_date',)


@admin.register(Post)
class PostAdmin(admin.ModelAdmin):
    list_display = ('id', 'title', 'category', 'pub_date')
    search_fields = ('title', 'content')
    list_filter = ('category', 'tags')
    filter_horizontal = ('tags',)
    inlines = [CommentInline]  # Комментарии прямо на странице поста!


@admin.register(Comment)
class CommentAdmin(admin.ModelAdmin):
    list_display = ('id', 'author', 'post', 'approved', 'created_date')
    list_filter = ('approved', 'created_date')
    search_fields = ('author', 'content')
    list_editable = ('approved',)  # Можно одобрять прям в списке
