from django.urls import path
from . import views

urlpatterns = [
    path('get_all_interest/', views.get_all_interest, name='get_all_interest'),

    path('get_user_interest/', views.get_user_interest, name='get_user_interest'),
    path('create_update_interest/', views.create_update_interest, name='create_update_interest'),

    path('get_all_goals/', views.get_all_goals, name='get_all_goals'),
    path('get_user_goals/', views.get_user_goals, name='get_user_goals'),
    path('create_update_goals/', views.create_update_goals, name='create_update_goals'),

]