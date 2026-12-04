# from django import forms
# from .models import Post

# class PostForm(forms.ModelForm):
#     class Meta:
#         model = Post
#         fields = ['title', 'content', 'category']

#WIDGET
# from django import forms
# from .models import Post

# class PostForm(forms.ModelForm):
#     class Meta:
#         model = Post
#         fields = ['title', 'content', 'category']
#         widgets = {
#             'title': forms.TextInput(attrs={'placeholder': 'Enter post title...', 'style': 'width: 100%; padding: 8px;'}),
#             'content': forms.Textarea(attrs={'placeholder': 'Write your story here...', 'rows': 5, 'style': 'width: 100%; padding: 8px;'}),
#             'category': forms.TextInput(attrs={'placeholder': 'e.g. Tech, Sport, Life', 'style': 'width: 100%; padding: 8px;'}),
#         }


# from django import forms
# # forms = Django's form tools.

# from .models import Post
# # Post = Our model.

# class PostForm(forms.ModelForm):
#     # PostForm = Form based on Model. ModelForm means "Make form from Model automatically".
#     class Meta:
#         model = Post
#         # model = This form is for Post.
#         fields = ['title', 'content', 'category']
        # fields = Show only these 3 fields. Do NOT show author, because we set author automatically in form_valid.
        # Do NOT show created_at, because Django sets date automatically.


from django import forms
from .models import Post

class PostForm(forms.ModelForm):
    class Meta:
        model = Post
        fields = ['title', 'content']