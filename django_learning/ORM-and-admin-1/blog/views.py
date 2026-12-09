from django.shortcuts import render,get_object_or_404
from django.db.models import F
from blog.models import Post
# Create your views here.
def index_view(request):
    posts = Post.objects.filter(published_date__gte="2026-12-8")
    context = {"posts":posts}
    return render(request, "blog/blog-home.html",context)
def single_view(request,id):
    post = get_object_or_404(Post, id=id)

    Post.objects.filter(id=post.id).update(
        counted_views=F('counted_views') + 1
    )

    post.refresh_from_db()

    context = {"post": post}
    return render(request, "blog/blog-single.html", context)