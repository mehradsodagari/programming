from django.urls import path,include
from blog.views import *
urlpatterns = [
    path("",index_view,name="index"),
    path("single",single_view,name="single")
]