from django.contrib import admin
from .models import Post  # 从当前目录的 models.py 中导入你刚刚创建的 Post 模型

admin.site.register(Post)  # 告诉 Django 后台：请帮我管理这个模型