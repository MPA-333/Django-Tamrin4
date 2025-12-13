from django.urls import path
from app.article.views import (
    ArticleView,
    ArticleDetailView,
    downloadArticleView,
    likeProccessView,
)

urlpatterns = [
    path("blog/", ArticleView.as_view(), name="articles"),
    path("blog/<int:pk>", ArticleDetailView.as_view(), name="article_detail"),
    path("blog/download-pdf/<int:pk>", downloadArticleView, name="download_pdf"),
    path("like-proccess/", likeProccessView, name="like"),
]
