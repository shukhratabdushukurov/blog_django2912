from django.urls import path
from . import views

# констукция адреса ссылки

urlpatterns = [
    path('', views.home_page, name='home'),
    path('about/', views.about_page, name='about'),
    path('contacts/', views.contacts_page, name='contacts'),
    path('faqs/', views.faqs_page, name='faqs'),
    path('articles/', views.articles_page, name='articles'),
    path('articles/category/<int:category_id>/', views.articles_by_category, name='category-articles'),
    path('articles/<int:article_id>/', views.article_detail, name='article-detail'),
    path('articles/create/', views.article_create, name='article-create'),
    path('articles/<int:article_id>/update', views.article_update, name='article-update'),
    path('articles/<int:article_id>/delete', views.article_delete, name='article-delete'),
    path('articles/<int:article_id>/vote/<str:action>/', views.add_vote, name='vote'),
    path('articles/search/', views.search, name='search'),
]