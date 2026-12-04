
# from django.urls import path
# # path = To create URL.

# from . import views
# # views = Import views.py. We need it for home and my_posts which are still Functions.
    
# from .views import PostListView, PostDetailView, PostCreateView, PostUpdateView, PostDeleteView
# # Import the 5 Classes from views.py. We need to import them to use them in urls.py.

# urlpatterns = [
#     path('', views.home, name='home'),
#     # '' = Home page, empty. views.home = Function, so NO .as_view(). name='home' = Nickname for template {% url 'home' %}

#     path('posts/', PostListView.as_view(), name='post_list'),
#     # 'posts/' = /posts/ - All Posts page.
#     # PostListView.as_view() = Turn Class into Function Django can call. MUST have .as_view(). Forget it = Crash.
#     # name='post_list' = Nickname. Template uses {% url 'post_list' %}. MUST match template exactly.

#     path('post/<int:pk>/', PostDetailView.as_view(), name='post_detail'),
#     # 'post/<int:pk>/' = /post/2/ - <int:pk> means number. Django will find Post 2 automatically.
#     # name='post_detail' = Template uses {% url 'post_detail' post.pk %}

#     path('create/', PostCreateView.as_view(), name='create_post'),
#     # 'create/' = /create/ - Create page.
#     # name='create_post' = Template uses {% url 'create_post' %}

#     path('post/<int:pk>/edit/', PostUpdateView.as_view(), name='update_post'),
#     # 'post/<int:pk>/edit/' = /post/2/edit/ - Edit Post 2.
#     # View is PostUpdateView, but URL name is STILL update_post. Don't confuse Class name with URL name.
#     # Template uses {% url 'update_post' post.pk %}, NOT {% url 'PostUpdateView' %}

#     path('post/<int:pk>/delete/', PostDeleteView.as_view(), name='delete_post'),
#     # 'post/<int:pk>/delete/' = /post/2/delete/
#     # name='delete_post' = Template uses {% url 'delete_post' post.pk %}

#     path('my-posts/', views.my_posts, name='my_posts'),
#     # 'my-posts/' = /my-posts/
#     # views.my_posts = Function, so NO .as_view().
#     # name='my_posts' = Template uses {% url 'my_posts' %}
# ]



from django.urls import path
from django.contrib.auth import views as auth_views
from . import views
from .views import PostListView, PostDetailView, PostCreateView, PostUpdateView, PostDeleteView

urlpatterns = [
    path('', views.home, name='home'),
    path('posts/', PostListView.as_view(), name='post_list'),
    path('post/<int:pk>/', PostDetailView.as_view(), name='post_detail'),
    path('post/new/', PostCreateView.as_view(), name='create_post'),
    path('post/<int:pk>/edit/', PostUpdateView.as_view(), name='edit_post'),
    path('post/<int:pk>/delete/', PostDeleteView.as_view(), name='delete_post'),
    path('my-posts/', views.my_posts, name='my_posts'),
    path('signup/', views.signup, name='signup'),
    path('login/', auth_views.LoginView.as_view(template_name='blog/login.html'), name='login'),
    path('logout/', views.logout_view, name='logout'),
]