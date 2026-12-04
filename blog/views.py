
# from django.shortcuts import render
# # render = To show HTML file to user. We still need it for home and my_posts which are still Functions.

# from django.contrib.auth.decorators import login_required
# # login_required = For Functions. It says "If user is not logged in, send to Login page". We use it for my_posts.

# from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
# # Mixins = Same as decorators, but for Classes. Functions use @decorator, Classes use Mixin.
# # LoginRequiredMixin = Same as @login_required. If not logged in, go to Login.
# # UserPassesTestMixin = Security guard. It asks test_func "Can this user do this?" If test_func returns True, allow. If False, show 403 Forbidden.

# from django.contrib import messages
# # messages = To show "Post created successfully!" green message after save.

# from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
# # These are the 5 ready-made Classes Django gives us for FREE. We don't write them, we just use them.

# from django.urls import reverse_lazy
# # reverse_lazy = To find URL by its name. Example: reverse_lazy('post_detail') = /post/2/
# # We use reverse_lazy NOT reverse because Class loads before urls.py is ready. lazy means "Wait until urls are ready, then find it".

# from .models import Post
# # Post = Our model, our database table. We import it from models.py in same folder. Dot means "same folder".

# from .forms import PostForm
# # PostForm = Our form with title, content, category. We import it from forms.py. CBV will use this same form.

# # ----------------------------------------------------

# # HOME - Keep as Function, it's simple
# def home(request):
#     posts = Post.objects.all().order_by('-created_at')[:3]
#     # Post.objects.all() = Get ALL posts from database.
#     # .order_by('-created_at') = Newest first. Minus means reverse, newest on top.
#     # [:3] = Take only first 3. We don't want to show all posts on Home, only 3 latest.
#     return render(request, 'blog/home.html', {'posts': posts})
#     # render = Show home.html file.
#     # {'posts': posts} = Send the 3 posts to HTML. In HTML we will write {% for post in posts %}

# # ----------------------------------------------------

# # 1. LIST - Was: def post_list
# class PostListView(ListView):
#     # class = We are creating a Class, not a Function. Name ends with View.
#     # (ListView) = We are inheriting ListView. That means "Django, give me all the List power for free".
#     model = Post
#     # model = Which table to get data from? Post table.
#     template_name = 'blog/post_list.html'
#     # template_name = Which HTML file to show? This file.
#     context_object_name = 'posts'
#     # context_object_name = What name should HTML use? In HTML we write {% for post in posts %}
#     # If we don't write this, Django will call it object_list, which is confusing. So we rename to posts.
#     ordering = ['-created_at']
#     # ordering = In what order? Newest first.
#     paginate_by = 5
#     # paginate_by = Show only 5 per page. Django does pagination FREE. No extra code.

# # ----------------------------------------------------

# # 2. DETAIL - Was: def post_detail
# class PostDetailView(DetailView):
#     # (DetailView) = Give me Detail power for free. Detail = Show 1 post.
#     model = Post
#     # model = Get from Post table.
#     template_name = 'blog/post_detail.html'
#     # template_name = Show this HTML.
#     context_object_name = 'post'
#     # context_object_name = In HTML we write {{ post.title }}, {{ post.content }}
#     # Django will automatically find the post by pk from URL. Example: /post/2/ -> Find Post 2. You don't need get_object_or_404 anymore.

# # ----------------------------------------------------

# # 3. CREATE - Was: def create_post
# class PostCreateView(LoginRequiredMixin, CreateView):
#     # LoginRequiredMixin = Must be logged in, else go to Login. Must come FIRST before CreateView.
#     # (CreateView) = Give me Create power. Show form + Save.
#     model = Post
#     # model = We are creating a Post.
#     form_class = PostForm
#     # form_class = Which form to show? PostForm with title, content, category.
#     template_name = 'blog/post_form.html'
#     # template_name = Show this HTML with the form.

#     def form_valid(self, form):
#         # form_valid = This runs when user presses Save and form is correct. It runs BEFORE saving.
#         # We need it because form has NO author field. User does not fill author. We must fill it.
#         form.instance.author = self.request.user
#         # form.instance = The post we are about to save, but not yet saved.
#         # .author = Set author field.
#         # self.request.user = The logged in user. self.request means "request of this Class".
#         # So: Author = Logged in user.
#         messages.success(self.request, 'Post created successfully!')
#         # messages.success = Show green message "Post created successfully!"
#         return super().form_valid(form)
#         # super().form_valid(form) = "Okay Django, now save it normally". super means "Call the parent Class, Django's original save".

#     def get_success_url(self):
#         # get_success_url = After save, where to go?
#         return reverse_lazy('post_detail', kwargs={'pk': self.object.pk})
#         # reverse_lazy('post_detail') = Find URL named post_detail.
#         # kwargs={'pk': self.object.pk} = With pk = The post we just saved. self.object = The post we just saved.
#         # Example: If we just created Post 10, go to /post/10/

# # ----------------------------------------------------

# # 4. UPDATE - Was: def update_post
# class PostUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
#     # LoginRequiredMixin = Must be logged in.
#     # UserPassesTestMixin = Must pass test_func security check.
#     # UpdateView = Show form filled with old data + Update.
#     model = Post
#     form_class = PostForm
#     template_name = 'blog/post_form.html'
#     # SAME template as Create. One template works for both. See explanation below.

#     def form_valid(self, form):
#         # Same as Create: Set author again before saving.
#         form.instance.author = self.request.user
#         messages.success(self.request, 'Post updated successfully!')
#         return super().form_valid(form)

#     def test_func(self):
#         # test_func = Security guard. Django will call this before allowing edit.
#         # Must return True or False.
#         post = self.get_object()
#         # self.get_object() = Get the post user wants to edit. Example: /post/2/edit/ -> Get Post 2.
#         return self.request.user == post.author
#         # return True if logged in user == owner of post. Allow edit.
#         # return False if logged in user != owner. Django will show 403 Forbidden automatically.
#         # This replaces old code: if post.author != request.user: return Forbidden

#     def get_success_url(self):
#         # After update, go to detail page of post we just updated.
#         return reverse_lazy('post_detail', kwargs={'pk': self.object.pk})

# # ----------------------------------------------------

# # 5. DELETE - Was: def delete_post
# class PostDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
#     # DeleteView = Show "Are you sure?" + Delete.
#     model = Post
#     template_name = 'blog/delete_post.html'
#     context_object_name = 'post'
#     # In delete HTML we write {{ post.title }} - "Are you sure you want to delete Post Title?"
#     success_url = reverse_lazy('my_posts')
#     # success_url = After delete, where to go? Go to My Posts.
#     # We use success_url (not get_success_url) because after delete, there is no post to go to. Post is gone. So we go to a fixed page.
#     # We use reverse_lazy because Class loads before urls.

#     def test_func(self):
#         # Same security: Only owner can delete.
#         post = self.get_object()
#         return self.request.user == post.author

# # ----------------------------------------------------

# # 6. MY POSTS - Keep as Function for now
# @login_required
# # @login_required = Must be logged in.
# def my_posts(request):
#     posts = Post.objects.filter(author=request.user).order_by('-created_at')
#     # Post.objects.filter(author=request.user) = Get ONLY posts where author = logged in user. Not all posts, only mine.
#     # .order_by('-created_at') = Newest first.
#     return render(request, 'blog/my_posts.html', {'posts': posts})
    # Show my_posts.html with my posts.




from django.shortcuts import render, redirect
from django.contrib.auth import logout
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.decorators import login_required
from django.contrib.auth.mixins import LoginRequiredMixin, UserPassesTestMixin
from django.views.generic import ListView, DetailView, CreateView, UpdateView, DeleteView
from .models import Post
from .forms import PostForm

# FUNCTIONS
def home(request):
    posts = Post.objects.all().order_by('-date_posted')[:3]
    return render(request, 'blog/home.html', {'posts': posts})

def signup(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')
    else:
        form = UserCreationForm()
    return render(request, 'blog/signup.html', {'form': form})

def logout_view(request):
    logout(request)
    return redirect('home')

@login_required
def my_posts(request):
    posts = Post.objects.filter(author=request.user).order_by('-date_posted')
    return render(request, 'blog/my_posts.html', {'posts': posts})

# CLASSES
class PostListView(ListView):
    model = Post
    template_name = 'blog/post_list.html'
    context_object_name = 'posts'
    ordering = ['-date_posted']

class PostDetailView(DetailView):
    model = Post
    template_name = 'blog/post_detail.html'

class PostCreateView(LoginRequiredMixin, CreateView):
    model = Post
    form_class = PostForm
    template_name = 'blog/post_form.html'
    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)

class PostUpdateView(LoginRequiredMixin, UserPassesTestMixin, UpdateView):
    model = Post
    form_class = PostForm
    template_name = 'blog/post_form.html'
    def form_valid(self, form):
        form.instance.author = self.request.user
        return super().form_valid(form)
    def test_func(self):
        return self.request.user == self.get_object().author

class PostDeleteView(LoginRequiredMixin, UserPassesTestMixin, DeleteView):
    model = Post
    template_name = 'blog/post_confirm_delete.html'
    success_url = '/'
    def test_func(self):
        return self.request.user == self.get_object().author