from .models import ArticleLike, ArticleDislike


def create_like_dislike(article):
    try:
        article.likes
    except Exception as e:
        ArticleLike.objects.create(article=article)

    try:
        article.dislikes
    except Exception as e:
        ArticleDislike.objects.create(article=article)

