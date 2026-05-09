from django.urls import path
from .views import (
    task_list,
    delete_task,
    complete_task,
    uncomplete_task, 
    completed_tasks,
    uncompleted_tasks,
    update_task,
)

urlpatterns = [
    path('', task_list, name='task_list'),
    
    path('delete/<int:task_id>/', delete_task, name='delete_task'),
    
    path('complete/<int:task_id>/', complete_task, name='complete_task'),
    
    path('uncomplete/<int:task_id>/', uncomplete_task, name='uncomplete_task'),
    
    path('completed/', completed_tasks, name='completed_tasks'),
    
    path('uncompleted/', uncompleted_tasks, name='uncompleted_tasks'),
    
    path('update/<int:task_id>/', update_task, name='update_task'),
]
