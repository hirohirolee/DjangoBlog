from django.views.generic import CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import Post
from .forms import PostForm

class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    form_class = PostForm
    template_name = 'post_form.html'
    success_url = reverse_lazy('index') # 發表成功導向首頁，這裡依你 urls 的首頁 name 決定
    login_url = '/admin/login/' # 未登入者阻斷並導向後台登入
    
    def form_valid(self, form):
        form.instance = form.save(commit=False)
        form.instance.author = self.request.user
        return super().form_valid(form)