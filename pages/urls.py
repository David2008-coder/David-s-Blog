from django.urls import path
from . import views

# urlpatterns = [
#     path('', views.home, name='home'),
#     path('about/', views.about, name='about')
# ]

urlpatterns = [
    path('contact/', views.contact_view, name='contact'), # when user goes to /contact/, call contact_view
]