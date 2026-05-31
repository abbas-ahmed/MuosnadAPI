from django.urls import path
from . import views

urlpatterns = [
    path('lang_view/', views.lang_view, name='lang_view'),

    path('get_all_fluent_learn/', views.get_all_fluent_learn, name='get_all_fluent_learn'),
    path('create_update_fluent/', views.create_update_fluent, name='create_update_fluent'),
    path('create_update_learn/', views.create_update_learn, name='create_update_learn'),

    path('delete_fluent/<str:pk>/', views.delete_fluent, name='delete_fluent'),
    # learn
    path('Learnlang_view/', views.Learnlang_view, name='Learnlang_view'),
    path('update_learn/', views.update_learn, name='update_learn'),
    path('delete_learn/<str:pk>/', views.delete_learn, name='delete_learn'),


]