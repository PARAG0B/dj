from django.urls import path
from . import views

urlpatterns = [
    path("anime/", views.anime, name="principal"),
    path("index/", views.poema, name="segundo"),
]