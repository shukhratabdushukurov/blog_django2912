from django.template import Library
from blog_app.models import Category, Article

register = Library()

@register.simple_tag()
def get_categories():
    return Category.objects.all()

@register.simple_tag()
def get_news():
    return Article.objects.all()