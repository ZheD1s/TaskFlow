from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='index'),
    path('delete/<int:task_id>/', views.delete_task, name='delete_task'),
    path('edit-ajax/<int:task_id>/', views.edit_task_ajax, name='edit_task_ajax'),
    path('add-ajax/', views.add_task_ajax, name='add_task_ajax'),
    path('toggle/<int:task_id>/', views.toggle_task, name='toggle_task'),
]
