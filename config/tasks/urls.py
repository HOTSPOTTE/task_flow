from django.urls import path
from . import views

urlpatterns = [

    path('', views.home, name='home'),

    path('login/', views.login_view, name='login'),

    path('register/', views.register_view, name='register'),

    path('logout/', views.logout_view, name='logout'),

    path('dashboard/', views.dashboard, name='dashboard'),

    path('tasks/', views.task_list, name='task_list'),

    path('tasks/create/', views.create_task, name='create_task'),

    path(
        'tasks/edit/<int:id>/',
        views.edit_task,
        name='edit_task'
    ),

    path(
        'tasks/delete/<int:id>/',
        views.delete_task,
        name='delete_task'
    ),
]