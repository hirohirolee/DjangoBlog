from django.db import models
from django.contrib.auth.models import User

class Post(models.Model):
    title = models.CharField(max_length=200, verbose_name="文章標題")
    content = models.TextField(verbose_name="文章內容") 
    author = models.ForeignKey(User, on_delete=models.CASCADE, related_name="posts", verbose_name="作者")
    created_at = models.DateTimeField(auto_now_add=True, verbose_name="發表時間")
    updated_at = models.DateTimeField(auto_now=True, verbose_name="更新時間")

    class Meta:
        ordering = ['-created_at']

    def __str__(self):
        return self.title
