from django.urls import path
from . import views  # 从当前目录导入 views（视图）

urlpatterns = [
    path('', views.post_list, name='post_list'), # 👈 告诉 Django，主页由 views.post_list 来展示
    path('post/<int:pk>/', views.post_detail, name='post_detail'), # 👈 新增这一行！
]