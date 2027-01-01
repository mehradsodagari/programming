from django.shortcuts import render,get_list_or_404,get_object_or_404
from django.db.models import F
from blog.models import *
# Create your views here.
def index_view(request):
    posts = get_list_or_404(Post)
    context = {"posts":posts}
    return render(request,"blog/blog-home.html",context)
def single_view(request,pid):
    post = get_object_or_404(Post,pk=pid)
    Post.objects.filter(pk=post.id).update(counted_views=F("counted_views")+1)
    previous_post = Post.objects.filter(pk__lt=post.pk).order_by("-pk").first()
    next_post = Post.objects.filter(pk__gt=post.pk).order_by("pk").first()
    post.refresh_from_db()
    context = {"post":post,
               "prev":previous_post,
               "next":next_post}
    return render(request,"blog/blog-single.html",context)