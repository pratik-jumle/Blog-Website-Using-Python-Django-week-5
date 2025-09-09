from django.urls import path
from . import views  # This imports your views (pages)

urlpatterns = [
    path('', views.index, name='index'),  # Homepage for the blog
]
