
from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('datail/<str:slug>/', views.datail, name='datail'), 
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path('Login',views.Login, name='Login'),
    
]
