from django.urls import path , include
from . import views
urlpatterns = [


     path('user_community/', views.user_all_community, name='user_community'),
     path('profile_community/<str:pk>/', views.view_user_profile_community, name='profile_community'),

     path('view_Followers_Following/', views.view_Followers_Following, name='view_Followers_Following'),
     #path('view_following/', views.view_following, name='view_following'),
]