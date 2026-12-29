from django.urls import path
from . import views

# констукция адреса ссылки

urlpatterns = [
    path('login/', views.login_page, name='login'),
    path('registration/', views.registration_page, name='registration'),
    path('profile/', views.profile_page, name='profile'),
    path('logout/', views.logout_user, name='logout'),
    path('<str:username>/profile/', views.show_author_profile, name='author_profile'),
]