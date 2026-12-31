from django.shortcuts import render
from django.shortcuts import render, redirect
from .static import constants
# Create your views here.

def addtasks(request):
    if request.method=="POST" and request.POST.get("task"):
       constants.tasks.append([request.POST.get("priority"),request.POST.get("task")])
    return render(request,"tasks/home.html")


def edit_tasks(request):
   return render(request,"tasks/edit_tasks.html",{'tasks':constants.tasks})



def delete_task(request,index):
   if request.method=="POST" and index<len(constants.tasks):
      constants.tasks.pop(index)
   return redirect("edit")