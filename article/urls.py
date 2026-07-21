from django.urls import path
from .views import PostCreateView
# 如果你有首頁的 view，假設叫 index_view
# from .views import index_view 

urlpatterns = [
    # 這是你剛才做的新增文章功能，網址是：http://127.0.0.1:8000/post/new/
    path('post/new/', PostCreateView.as_view(), name='post_create'),
    
    # 這裡可以放你的首頁（對應原本的 demo-index.html）
    # path('', index_view, name='index'), 
]