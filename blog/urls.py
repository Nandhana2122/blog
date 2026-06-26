from django.urls import path
from . import views

urlpatterns = [
    path('', views.login_view, name='login'),
    path('register/', views.register_view, name='register'),


    path('home/', views.home, name='home'),

    
    path('products/<str:category_name>/', views.category_view, name='category_view'),
    path('contact/', views.contact, name='contact'),
    path('logout/', views.logout_view, name='logout'),
]