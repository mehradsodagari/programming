from django.contrib import admin
from django.urls import path,include
from blog.views import *
app_name = "blog"
urlpatterns = [
    path("", index_view, name="index"),
    path("single/<int:id>/", single_view, name="single"),
]