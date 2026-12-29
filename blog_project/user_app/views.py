from django.shortcuts import render, redirect
from .forms import LoginForm, RegistrationForm
from django.contrib.auth import login, logout
from django.contrib.auth.decorators import login_required
from django.contrib.auth.models import User
from blog_app import utils
from django.core.paginator import Paginator


# Create your views here.

# Функции для вызова HTML-страниц

def login_page(request):
    next_url = request.GET.get('next', 'home')
    if request.method == "POST":
        form = LoginForm(data=request.POST)
        if form.is_valid():
            user = form.get_user()
            login(request, user)
            return redirect(next_url)
    else:
        form = LoginForm()
    context = {"form": form}
    return render(request, "user_app/login.html", context)


def registration_page(request):
    if request.method == "POST":
        form = RegistrationForm(data=request.POST)  # словарь с отправленными данными
        if form.is_valid():  # проверяет правильность отправленных данных
            form.save()  # сохранение нового пользователя в БД
            return redirect('login')  # перенапрвление на страницу входа после регистрации
    else:
        form = RegistrationForm()
    context = {"form": form}
    return render(request, "user_app/registration.html", context)


def _get_user_data_context(user, request):
    articles = user.article_set.all()
    for art in articles:
        utils.create_like_dislike(art)
    total_articles = articles.count()
    total_articles_views = sum([item.views_quantity for item in articles])
    total_likes = sum([item.likes.user.count() for item in articles])
    total_dislikes = sum([item.dislikes.user.count() for item in articles])
    total_comments = sum([item.articlecomment_set.count() for item in articles])

    paginator = Paginator(articles, 3)
    page = request.GET.get('page')
    articles = paginator.get_page(page)

    return {"user": user,
            "articles": articles,
            "total_articles": total_articles,
            "total_articles_views": total_articles_views,
            "total_likes": total_likes,
            "total_dislikes": total_dislikes,
            "total_comments": total_comments}



@login_required(login_url='login')
def profile_page(request):
    user = request.user
    context = _get_user_data_context(user, request)
    return render(request, "user_app/profile.html", context)


def logout_user(request):
    logout(request)
    return redirect('home')


def show_author_profile(request, username):
    user = User.objects.get(username=username)
    context = _get_user_data_context(user, request)
    return render(request, "user_app/profile.html", context)
