from django.shortcuts import render, get_object_or_404
from blog.models import Category, Post, NUMBER_OF_PUBLICATIONS


def index(request):
    template = 'blog/index.html'
    posts = Post.objects.published().order_by(
        '-pub_date')[:NUMBER_OF_PUBLICATIONS]
    context = {'posts': posts}
    return render(request, template, context)


def post_detail(request, post_id):
    template = 'blog/detail.html'
    post = get_object_or_404(
        Post.objects.published(),
        pk=post_id,
    )

    context = {'post': post}
    return render(request, template, context)


def category_posts(request, category_slug):
    template = 'blog/category.html'
    category = get_object_or_404(
        Category,
        slug=category_slug,
        is_published=True,
    )
    posts = Post.objects.published().filter(
        category=category).order_by('-pub_date')
    context = {'category': category, 'post_list': posts}
    return render(request, template, context)
