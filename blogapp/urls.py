from django.urls import path
from . import views


urlpatterns = [
    path('blogpage/', views.blogpage, name='blogpage'),
    path('read/', views.read, name='read'),
]