from django import forms
from .models import Post

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'content']
        widgets = {
            'title': forms.TextInput(attrs={
                'placeholder': '輸入文章標題...',
                'autocomplete': 'off'
            }),
            # 我們會用 JavaScript 把這個 textarea 隱藏，並將 Quill 的內容同步進來
            'content': forms.Textarea(attrs={'id': 'hidden-content', 'style': 'display:none;'}),
        }