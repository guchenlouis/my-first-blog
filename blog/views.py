from django.shortcuts import render, get_object_or_404  # 👈 1. 确保导入了 get_object_or_404
from django.utils import timezone
from .models import Post

def post_list(request):
    posts = Post.objects.filter(published_date__lte=timezone.now()).order_by('published_date')
    return render(request, 'blog/post_list.html', {'posts': posts})

# 👈 2. 崭新的详情页视图大脑
def post_detail(request, pk):
    # 去数据库里捞出主键等于 pk 的那一篇文章，如果黑客乱输一个不存在的数字，直接优雅地返回 404 页面
    post = get_object_or_404(Post, pk=pk)
    return render(request, 'blog/post_detail.html', {'post': post})