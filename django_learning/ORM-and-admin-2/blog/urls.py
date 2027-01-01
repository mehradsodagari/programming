from django.urls import path,include
from blog.views import *
app_name= "blog"
urlpatterns = [
    path("",index_view,name="index"),
    path("post-<int:pid>",single_view,name="single")
]