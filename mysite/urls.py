"""
URL configuration for mysite project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/6.0/topics/http/urls/
"""
from django.contrib import admin
from django.urls import path, include  # 👈 1. 这里加上了 ", include"

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('blog.urls')),     # 👈 2. 新增了这一行，注意末尾的逗号
]