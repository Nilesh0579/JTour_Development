from django.urls import path
from . import views

urlpatterns=[
    path('',views.home, name='home'),
    path('about/',views.about, name='about'),
    path('explore/',views.explore, name='explore'),
    path('contact-us/', views.contact_page, name='contact_page'),

    path('contact/', views.contact, name='contact'),
    path('signup/', views.signup, name='signup'),
    path('login/', views.user_login, name='user_login'),
    path('logout/', views.logout, name='logout'),

    path('destination/<int:destination_id>/', views.destination_detail, name='destination_detail'),
    path('destination/<int:destination_id>/book/', views.create_booking, name='create_booking'),
    path('my_bookings/', views.my_bookings, name='my_bookings'),
    path('dashboard/' , views.dashboard, name='dashboard'),
]