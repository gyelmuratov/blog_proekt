from django.views.generic import ListView, DetailView

from .models import Blog
from django.shortcuts import render, get_object_or_404


# def BlogListView(request):
#     template_name = 'blog_list.html'
#     blogs = Blog.objects.all()
#     context = {
#         'blogs': blogs,
#     }
#     return render(request, 'home.html', context=context)
#
# def BlogDetailView(request, id):
#    blog = get_object_or_404(Blog, id=id)
#    context = {
#        'blog': blog
#    }
#    return render(request, 'blog_detail.html', context=context)

class BlogListView(ListView):
    model = Blog
    template_name = 'home.html'
    context_object_name = 'blogs'

class BlogDetailView(DetailView):
    model = Blog
    template_name = 'blog_detail.html'
    context_object_name = 'blog'

