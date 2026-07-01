from django.shortcuts import render
from django.utils import timezone
from .models import Post  # 👈 1. 导入我们的 Post 模型

def post_list(request):
    # 👈 2. 用刚刚学到的 ORM 语法，捞出所有已发布且按发布时间排序的文章
    posts = Post.objects.filter(published_date__lte=timezone.now()).order_by('published_date')
    
    # 👈 3. 关键：把捞出来的真实文章 posts，放进原本空着的大括号口袋里传给网页！
    return render(request, 'blog/post_list.html', {'posts': posts})