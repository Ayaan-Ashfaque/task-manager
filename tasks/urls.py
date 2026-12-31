from django.urls import path
from . import views

urlpatterns=[
    path('',views.addtasks,name="home"),
    path("edit",views.edit_tasks,name="edit"),
    path("delete/<int:index>/", views.delete_task, name="delete_task")

]
