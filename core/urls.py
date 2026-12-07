from django.urls import path
from . import views

urlpatterns=[
    path('',views.home, name='home'),
    path('contact/', views.contact, name='contact'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.user_login, name='user_login'),
    path('logout/', views.logout, name='logout'),
    path('destination/<int:destination_id>/', views.destination_detail, name='destination_detail'),
]